---
name: gcp-knowledge-catalog
description: >
  Google Cloud (GCP) の Knowledge Catalog (旧 Dataplex Universal Catalog / Dataplex)。entries / aspects / entry links、検索、business glossary、data products、データ品質 / profiling、lineage、Data Lineage API / MCP。entry types、変更履歴、メタデータ import / export、セマンティック検索、data domains、context enrichment / insights、Data Catalog からの移行、gcloud dataplex / datalineage、dataplex.googleapis.com。policy tag・BigQuery 本体は gcp-bigquery。
user-invocable: false
---

# gcp-knowledge-catalog

Google Cloud (GCP) のデータカタログ・データガバナンス系スキル。Knowledge Catalog（旧 Dataplex Universal Catalog）の概要・メタデータモデル（entry・entry group・entry type・aspect・aspect type・完全修飾名）、entry link / entry link type、メタデータの import（metadata job）とコネクタ、検索（セマンティック検索・検索構文・Cloud Storage の discovery）、context sets・enrichment task・data insights・data relationships、business glossary・data products（data contract を含む）・data domains・governance workflow、データ品質（Auto data quality・data product の rollup scan・ルールの再利用・システムのルールテンプレート）とデータ プロファイリング、データ リネージ（Data Lineage API・OpenLineage・リネージのビュー・取り込みの制御・remote MCP server）、CMEK・VPC Service Controls・監査ログ・モニタリング・メタデータの変更フィード・変更履歴（Preview）、廃止された Data Catalog の概要・廃止告知と Knowledge Catalog への導線を扱う。gcloud 2 グループ（`dataplex` / `datalineage`）・REST 2 API・IAM 4 ファイルの機械生成ページを併せて収録する。

参照本文は英語（公式ドキュメントの原語）。

**名称**: Knowledge Catalog は旧 Dataplex Universal Catalog で、API・gcloud グループ・IAM の名前は `dataplex` のまま（API は `dataplex.googleapis.com`、gcloud は `gcloud dataplex`、ロールは `roles/dataplex.*`。`overview-setup-iam/introduction.md` の Notes）。リネージは別 API の Data Lineage API（`gcloud datalineage`、ロールは `roles/datalineage.*`）。

**Data Catalog は廃止されている**。`security-monitoring-data-catalog/deprecations.md` の表は Data Catalog を Deprecated date "February 3, 2025"、Shutdown date "June 1, 2026" と記載する。ただし Policy Tag Manager（taxonomy・policy tag）は廃止されず（"isn't deprecated"、`datacatalog.googleapis.com` で提供が続く。BigQuery の列レベルのアクセス制御と動的データマスキングが使う）、**Data Catalog / Policy Tag Manager の `gcloud data-catalog`・REST（`datacatalog`）・IAM ロールは `gcp-bigquery` にあり、本スキルには無い**（`gcloud data-catalog` の `search` / `entries` / `entry-groups` / `tags` / `tag-templates` は gcloud 596.0.0 で削除）。本スキルは Data Catalog の概要・廃止告知・Knowledge Catalog への移行の導線だけを扱う。

## ディレクトリ構成

```text
skills/gcp-knowledge-catalog/
  SKILL.md
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0 / 596.0.1 の help（2 グループ）
      README.md
      dataplex/                   # Knowledge Catalog（旧 Dataplex）
        README.md
        dataplex-entries-1.md ... dataplex-zones.md   # 63 ファイル（entries / entry-groups / entry-types /
                                                      # aspect-types / entry-links / glossaries / data-products /
                                                      # datascans / metadata-jobs / context / encryption-config /
                                                      # lakes / zones / assets / tasks / dbt ほか）
      datalineage/                # Data Lineage API
        README.md
        datalineage-config.md
        datalineage-lineage-events.md
        datalineage-processes.md
        datalineage-runs.md
    rest/                         # 機械生成: Discovery 由来のメソッド表
      README.md
      dataplex/                   # Cloud Dataplex API
        README.md
        dataplex-1.md
        dataplex-2.md
      datalineage/                # Data Lineage API
        README.md
        datalineage.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ
      README.md
      dataplex/
        README.md
        dataplex-1.md ... dataplex-3.md
      datalineage/
        README.md
        datalineage.md
    iam/                          # 機械生成: IAM roles-permissions reference
      README.md
      dataplex-1.md               # Knowledge Catalog（part 1: ロール）
      dataplex-2.md               # part 2: ロールと権限
      dataplex-3.md               # part 3: 権限
      datalineage.md              # Data Lineage API
    overview-setup-iam/                  # 概要・メタデータモデル・context・名称変更・API 有効化・IAM・完全修飾名・FAQ
      README.md
      <page>.md
    entries-aspects-metadata-import/     # aspect・entry link / entry link type・メタデータ追加・メタデータ import / export・コネクタ・managed connectivity
      README.md
      <page>.md
    search-discovery/                    # 検索の概要・アセットの検索・検索構文・Cloud Storage の discovery
      README.md
      <page>.md
    context-enrichment-insights/         # context sets・enrichment task・data insights・data relationships
      README.md
      <page>.md
    glossaries-data-products-domains/    # business glossary・data products・data contract・data domains・governance workflow
      README.md
      <page>.md
    data-quality-profiling/              # Auto data quality・ルールの再利用・ルールテンプレート・legacy の品質 task・data product の rollup scan・プロファイリング
      README.md
      <page>.md
    data-lineage/                        # リネージの概要・クイックスタート・ビュー・OpenLineage・取り込みの制御・remote MCP server
      README.md
      <page>.md
    security-monitoring-data-catalog/    # CMEK・VPC SC・監査ログ・モニタリング・変更フィード・変更履歴（Preview）・廃止告知・Data Catalog
      README.md
      <page>.md
```

`references/gcloud/` のグループ（2）: `dataplex` / `datalineage`。`references/rest/` `references/rest-schemas/` の API（2）: `dataplex`（Cloud Dataplex API v1）/ `datalineage`（Data Lineage API v1）。`references/iam/` のファイル（4）: `dataplex-1` / `dataplex-2` / `dataplex-3`（`dataplex` サービスを 3 分割）/ `datalineage`。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）。全体像は `overview-setup-iam/introduction.md` と `metadata-overview.md`
2. gcloud コマンド → `references/gcloud/README.md` からグループを選び、グループの README.md → コマンドページへ。Knowledge Catalog は `dataplex`、リネージは `datalineage`。GA のコマンドは `gcloud help` の全文、alpha・beta のコマンドは NAME と SYNOPSIS（GA の無いコマンドは EXAMPLES も。残りは `gcloud alpha|beta <command> --help`）。`dataplex` は GA と alpha、`datalineage` は GA・beta・alpha のトラックがあり、`dataplex entry-links` は alpha のみ
3. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は `dataplex` / `datalineage` の 2 つ
4. IAM ロール・権限 → `references/iam/README.md` の索引から引く。ロール ID（例: `roles/dataplex.catalogAdmin`・`roles/dataplex.dataScanAdmin`・`roles/datalineage.viewer`）で `references/iam/` 配下を grep して該当ファイルを特定する（`dataplex` は 3 ファイルに分かれる）。ロールの用途の解説は `overview-setup-iam/iam-roles.md`、アクセス制御の考え方は `iam-and-access-control.md`
5. Data Catalog の廃止・移行 → `security-monitoring-data-catalog/deprecations.md`（日付）→ `data-catalog-overview.md` → `lineage-data-catalog.md`。廃止告知がリンクする移行ガイド（`dataplex/docs/transition-to-dataplex-catalog`）は `knowledge-catalog/docs/introduction` へリダイレクトされ（2026-12-24 に確認）、専用の移行手順ページは無い（リダイレクト先の内容は `overview-setup-iam/introduction.md`）。Policy Tag Manager の API・gcloud・IAM は `gcp-bigquery`
6. 旧 Dataplex の lakes・zones・assets・tasks のコマンド・メソッドは `references/gcloud/dataplex/`（`dataplex-lakes.md` ほか）と `references/rest/dataplex/` にある（ガイドは収録していない）
7. 収録外のガイド（enrichment の個別手順・カスタムコネクタ・料金等）は下記「対象外」

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Knowledge Catalog の概要・旧名称（Dataplex Universal Catalog）との関係・context graph・FAQ | overview-setup-iam | [references/overview-setup-iam/README.md](references/overview-setup-iam/README.md) |
| entry / entry group / entry type / aspect / aspect type の概念・完全修飾名（FQN）・system entry group | overview-setup-iam | [references/overview-setup-iam/README.md](references/overview-setup-iam/README.md) |
| API の有効化・IAM とアクセス制御・事前定義ロールの説明 | overview-setup-iam | [references/overview-setup-iam/README.md](references/overview-setup-iam/README.md) |
| entry link type / entry link（作成・更新・lookup・一覧・削除、必要なロール） | entries-aspects-metadata-import | [references/entries-aspects-metadata-import/README.md](references/entries-aspects-metadata-import/README.md) |
| aspect の概念（placement level・scoping rules）・BigQuery テーブル entry へのカスタム aspect の追加 | entries-aspects-metadata-import | [references/entries-aspects-metadata-import/README.md](references/entries-aspects-metadata-import/README.md) |
| メタデータの import（metadata job・sync mode・import ファイル・job の確認）・export（export job・job scope・Cloud Storage への出力・BigQuery での分析） | entries-aspects-metadata-import | [references/entries-aspects-metadata-import/README.md](references/entries-aspects-metadata-import/README.md) |
| 構築済みコネクタ（Palantir Foundry Ontology を含む）・open source connectors（`kc-connector`）・managed connectivity（カスタムコネクタ・Workflows の概念）・コネクタ job の管理 | entries-aspects-metadata-import | [references/entries-aspects-metadata-import/README.md](references/entries-aspects-metadata-import/README.md) |
| アセットの検索（コンソール / API / gcloud）・セマンティック検索の概要・検索構文 | search-discovery | [references/search-discovery/README.md](references/search-discovery/README.md) |
| Cloud Storage の discovery（自動検出と BigQuery への公開） | search-discovery | [references/search-discovery/README.md](references/search-discovery/README.md) |
| context sets・context の enrichment task（概要・作成） | context-enrichment-insights | [references/context-enrichment-insights/README.md](references/context-enrichment-insights/README.md) |
| 構造化データの data insights（概要・利用）・data relationships | context-enrichment-insights | [references/context-enrichment-insights/README.md](references/context-enrichment-insights/README.md) |
| business glossary（クイックスタート）・glossary と entry link の import / export の概要 | glossaries-data-products-domains | [references/glossaries-data-products-domains/README.md](references/glossaries-data-products-domains/README.md) |
| data products の概要・利用（共有された data product の表示を含む）・data contract、data domains の概要・作成（IAM ポリシーの設定を含む） | glossaries-data-products-domains | [references/glossaries-data-products-domains/README.md](references/glossaries-data-products-domains/README.md) |
| governance workflow の概要・リクエストの管理 | glossaries-data-products-domains | [references/glossaries-data-products-domains/README.md](references/glossaries-data-products-domains/README.md) |
| Auto data quality（ルール・スキャン・結果・品質スコア）の概要 | data-quality-profiling | [references/data-quality-profiling/README.md](references/data-quality-profiling/README.md) |
| データ品質ルール（テンプレート）の再利用・システムのルールテンプレート一覧・legacy の data quality tasks | data-quality-profiling | [references/data-quality-profiling/README.md](references/data-quality-profiling/README.md) |
| data product の data quality rollup scan | data-quality-profiling | [references/data-quality-profiling/README.md](references/data-quality-profiling/README.md) |
| データ プロファイリングの概要 | data-quality-profiling | [references/data-quality-profiling/README.md](references/data-quality-profiling/README.md) |
| データ リネージの概要（Data Lineage API・process / run / event・対応システム）・追跡のクイックスタート | data-lineage | [references/data-lineage/README.md](references/data-lineage/README.md) |
| リネージの利用・外部システムのリネージの手動記録・グラフのビュー・OpenLineage 連携・取り込みの制御・トラブルシューティング | data-lineage | [references/data-lineage/README.md](references/data-lineage/README.md) |
| data lineage の remote MCP server（エンドポイント・ロール・OAuth スコープ） | data-lineage | [references/data-lineage/README.md](references/data-lineage/README.md) |
| メタデータの変更履歴（Preview。一覧・フィルタ・差分・revert） | security-monitoring-data-catalog | [references/security-monitoring-data-catalog/README.md](references/security-monitoring-data-catalog/README.md) |
| CMEK・VPC Service Controls・監査ログ・モニタリング（DCU のコスト）・メタデータの変更フィード | security-monitoring-data-catalog | [references/security-monitoring-data-catalog/README.md](references/security-monitoring-data-catalog/README.md) |
| Knowledge Catalog / Data Catalog の廃止告知（日付）・Data Catalog の概要・Data Catalog とのリネージ連携 | security-monitoring-data-catalog | [references/security-monitoring-data-catalog/README.md](references/security-monitoring-data-catalog/README.md) |
| gcloud コマンド（`dataplex` / `datalineage`）を調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| Knowledge Catalog のコマンド（entries・entry-groups・entry-types・aspect-types・glossaries・data-products・datascans・metadata-jobs・context・lakes・zones・assets・tasks） | gcloud/dataplex | [references/gcloud/dataplex/README.md](references/gcloud/dataplex/README.md) |
| Data Lineage のコマンド（config・lineage-events・processes・runs） | gcloud/datalineage | [references/gcloud/datalineage/README.md](references/gcloud/datalineage/README.md) |
| REST のメソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| 各 API のメソッド | rest/`<api>`（`dataplex` / `datalineage`） | [references/rest/dataplex/README.md](references/rest/dataplex/README.md)、[references/rest/datalineage/README.md](references/rest/datalineage/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型 | rest-schemas/`<api>`（rest/ と同じ 2 API） | [references/rest-schemas/dataplex/README.md](references/rest-schemas/dataplex/README.md)、[references/rest-schemas/datalineage/README.md](references/rest-schemas/datalineage/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/dataplex.*` / `roles/datalineage.*`） | iam | [references/iam/README.md](references/iam/README.md) |

## 他スキルとの使い分け

- `gcp-bigquery` — BigQuery 本体・GoogleSQL・BigLake / Lakehouse。Policy Tag Manager（policy tag による列レベルのアクセス制御・動的データマスキング）と、`gcloud data-catalog`・REST（`datacatalog`）・IAM（`datacatalog`）の機械生成ページもこちら。本スキルの品質スキャン・プロファイリングは BigQuery テーブルを対象にするが、テーブルそのものの扱いは `gcp-bigquery`
- `gcp-storage` — Cloud Storage のバケット・オブジェクト。本スキルは Cloud Storage を catalog の entry にする discovery（`search-discovery`）のみ
- `gcp-databases-relational` / `gcp-databases-nosql` — Cloud SQL・Spanner・Bigtable 等のデータベース本体。本スキルはそれらを検索・カタログの対象の entry として扱う側
- `gcp-security` — Cloud KMS（CMEK の鍵）・VPC Service Controls（Access Context Manager）。本スキルは Knowledge Catalog 側の CMEK・perimeter の設定（`security-monitoring-data-catalog`）。Sensitive Data Protection は `gcp-sdp-fraud-defense`
- `gcp-security-compliance` — Security Command Center・Assured Workloads 等のコンプライアンス
- `gcp-observability` — Cloud Logging・Cloud Monitoring・監査ログ全般。本スキルは Knowledge Catalog の監査ログのメソッド・metrics・DCU コストの確認
- `gcp-foundation` — IAM の基礎・リソース階層・プロジェクト・サービス有効化。本スキルは Knowledge Catalog / Data Lineage 固有のロール・権限
- `gcp-iac` — Terraform・Infrastructure Manager による構成管理
- `gcp-cli` — gcloud のインストール・設定・認証
- `gcp-client-libraries` — クライアントライブラリ共通パターン（Knowledge Catalog 専用のライブラリガイドは本スキルに無い）
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `gcp-data-pipelines` — Dataflow・Managed Service for Apache Spark・Cloud Composer（リネージの取得元になる処理基盤）
- `gcp-agent-platform` — Agent Platform（旧 Vertex AI）。本スキルは Knowledge Catalog 側の context・メタデータ

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 個別手順の長いガイド: entry のメタデータの手動 enrichment（`enrich-entries-metadata`）・カスタムソースの取り込み（`ingest-custom-sources`）・カスタムコネクタの開発（`develop-custom-connector`）と Workflows による import（`import-using-workflows-custom-source`）の手順。後の 2 つの要点は `entries-aspects-metadata-import/managed-connectivity-overview.md` で収録
- Auto data quality の手順（`use-auto-data-quality`）・データ プロファイリングの手順（`use-data-profiling`）・データ品質の確認（`check-data-quality`）。概要は `data-quality-profiling` で受けている
- glossary の管理（`manage-glossaries`）・data products の管理・作成（`manage-data-products`・`create-data-products`。data contract の節のみ `glossaries-data-products-domains/data-product-contracts.md` で収録）・data domains のリソース管理（`data-domains-resources`）・Google Sheets を使う import / export
- リネージの取り込み設定（`configure-lineage-ingestion`）・streaming API による検索の手順（`search-lineage-streaming-api`。要点は `data-lineage/about-data-lineage.md` の Notes）・各システム（BigQuery・Managed Service for Apache Spark・Airflow 等）のリネージ連携の個別ページ
- メタデータの通知（`receive-metadata-notifications`）・Terraform の手順（`terraform`、構成管理は `gcp-iac`）・クライアントライブラリ（`libraries`）・Looker のメタデータ
- 検索結果の説明（`search-explainability`、取得時に twin が 404 だったため）
- 旧 Dataplex の lakes・zones・assets・tasks（Dataplex Explore 等）のガイド。コマンド・メソッドの機械生成ページ（`references/gcloud/dataplex/`・`references/rest/dataplex/`）のみ収録
- 廃止済み Data Catalog の手順ページ（`tag-bigquery-dataset` 等の 17 ページ）と、Data Catalog・Policy Tag Manager の機械生成ページ（`gcp-bigquery` の担当）
- samples・quotas・SLA・release notes
- 料金（取得していない）。https://docs.cloud.google.com/dataplex/pricing と https://docs.cloud.google.com/data-catalog/pricing-examples は未収録

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-12-24（追加・更新したページと追記。各ページの `Source:` 行が正）、他の手書きガイドは 2026-11-19（`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分。gcloud 593.0.0 / 596.0.1 の help、Discovery document、roles-permissions ページ。各ページ Notes に記載）
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、IAM の取得日 2026-11-14（`datalineage`）と 2026-12-23（`dataplex`）が混在する（REST・スキーマは全ページ google-api-python-client v2.204.1）
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 8 カテゴリは公式ガイド由来の手書き
- 公式の例の一部は安全性・正しさのため修正している（フェンス直前に `Adapted (not in the official docs)` の行を置き、ページの Notes にも記載。例: `glossaries-data-products-domains/data-domains-create.md` の `getIamPolicy` / `setIamPolicy`、`data-quality-profiling/reuse-data-quality-rules.md` の heredoc）。gcloud help の例の誤りは生成ページの Notes に `Corrected from the official docs:` として残す
- 変更・終了（references で確認したもの）:
  - `gcloud data-catalog` の `search` / `entries` / `entry-groups` / `tags` / `tag-templates` は gcloud 596.0.0（2026-12-15）で削除（`security-monitoring-data-catalog/deprecations.md`）
  - `roles/viewer` から `dataplex.entries.getData` を削除（release note 2026-11-30。`overview-setup-iam/iam-roles.md`）
  - Data Catalog: Deprecated date "February 3, 2025"、Shutdown date "June 1, 2026"（`security-monitoring-data-catalog/deprecations.md`）。Policy Tag Manager は廃止されない
  - Data Catalog とのリネージ連携は非推奨で、Knowledge Catalog とのリネージ連携は GA（`security-monitoring-data-catalog/lineage-data-catalog.md`。日付の記載は無い）
  - Attribute Store: Deprecated date "February 18, 2025"、Shutdown date "February 18, 2026"、"Discontinued."（`security-monitoring-data-catalog/deprecations.md`）
  - data quality tasks は legacy で、公式は Auto data quality を推奨（`data-quality-profiling/data-quality-tasks-overview.md`。日付の記載は無い）
- 新しいメソッド・機能は公式 reference で確認する
