# Azure スキル群（azure-*）の引き継ぎ資料（保留中）

Microsoft Azure のリファレンススキル群 `azure-*` の作成計画・決定・前処理の結果をまとめた引き継ぎ資料。
計画・決定・生成器・取得データ・unit 一式（合計約 4.8 GB）の作業場所は gitignore 済みの `_/` 配下。生成器・検査ツールと小さな決定表は、別の PR でリポジトリ直下の `tools/azure/` に保管する（2026-12-11 時点。4 章）。取得データと生成した unit は保管しない。
ローカルのデータが失われても、本書だけで作業を最初から再開できることを目的とする。追跡 issue は #2280。

本書の数値は、2026-12-11 時点のローカル成果物（`_/tools/azure/` の Markdown・TSV・実行ログ）から転記した。
成果物で確認できなかった事項は「未確認」と明記する。

- 記法: `$Z` = `_/tools/azure`（durable。スクリプト・データ・生成物の置き場）、`$S` = セッションの scratch 配下の `azure/`（一時。消えてよい前提）。
- 本書の「ユーザー決定」はユーザーが判断したもの、「コーディネーター決定」は作業を統括したエージェントが判断したもの。両者は区別して書く。

## 目次

1. [状態](#1-状態)
2. [対象範囲とスキル構成](#2-対象範囲とスキル構成)
3. [出典・pin・ライセンス](#3-出典pinライセンス)
4. [生成器と検査](#4-生成器と検査)
5. [unit 数と PR の大きさ](#5-unit-数と-pr-の大きさ)
6. [ユーザー決定とコーディネーター決定（日付順）](#6-ユーザー決定とコーディネーター決定日付順)
7. [訂正の規則（AWS と同じ）](#7-訂正の規則aws-と同じ)
8. [再開の手順](#8-再開の手順)
9. [費用の見積もり（AWS 波 1 の実績から）](#9-費用の見積もりaws-波-1-の実績から)
10. [未確認・未決の事項](#10-未確認未決の事項)
11. [付録: ローカル成果物の一覧](#11-付録-ローカル成果物の一覧)

## 1. 状態

### 1.1 保留

- **2026-12-11 のユーザー判断で保留。** 再開の指示があるまで、issue の起票と PR の作成はしない。追跡 issue は #2280。
- 保留の記録は計画書 `_/local-plans/azure-skills.md` の冒頭「保留中（2026-12-11 時点）」節にもある。

### 1.2 済んでいること

| 項目 | 状態 | 主な成果物 |
| --- | --- | --- |
| Phase 0（取得方式・混入物・長いページ・サービス棚卸しと割り当て・退役・命名衝突・三ツール導入確認・ライセンス・REST / az / SDK / RBAC の棚卸し・見積もり・検査スクリプト） | 完了（2026-12-02） | `$Z/phase0-summary.md`、`$Z/phase0-A.md`、`$Z/phase0-B.md`、`$Z/decisions.md` |
| 機械生成器（REST・az CLI・RBAC・索引・Terraform azurerm・LICENSE.md・SKILL.md 部品） | 完了。最終の全件生成は `out/gen7` | `$Z/tools/gen_*.py`、`$Z/tools/gen_all.sh`、`$Z/layout.md`（v1.8） |
| 機械生成の全件生成と検査 | 完了（`run_checks.sh` の結果は 4.2 節） | `$Z/out/gen7/`、`$Z/out/gen7-checks/` |
| 手書きガイドの棚卸し・取得・整形 | 完了（unit v8） | `$Z/data/guides/pages-v8/`、`$Z/phase1-guides.md` |
| 全 unit の計画（PR 単位） | 完了: 手書きガイド 942 unit、機械生成 503 unit | `$Z/out/guides-units-v8/`、`$Z/out/units-v7/` |
| issue テンプレート | 手書きガイド用（テンプレート v3）と機械生成用（テンプレート m2）がある | `$Z/out/guides-units-v8/ISSUE_TEMPLATE.md`、`$Z/out/units-v7/ISSUE_TEMPLATE.md` |
| 規約 PR | fence の例外を足す規約 PR #1506 をマージ済み（commit `d7a51b186`、2026-12-02） | `AGENTS.md`、`CLAUDE.md` の `azure-*` の項 |

### 1.3 済んでいないこと

- issue の起票は 0 件。コンテンツ PR（`skills/azure-*`）は 0 件。マージ済みの Azure 関係 PR は規約 PR #1506 だけ。
- Azure のページが実際の AI レビュー（`ai-review / ai-review-gate`）を通ったことはまだ無い。試行はすべてローカル（git・PR なし）で行った。
- 訂正の規則（7 章）は依頼書と issue テンプレートにまだ反映していない（再開の最初の作業。8.1 節）。
- 生成物・取得データの取得日は 2026-12-02。再開時に Learn の本文・REST spec・az CLI の版が進んでいれば、差分を見てから使う。

## 2. 対象範囲とスキル構成

### 2.1 目的と深さ

- 目的: Azure の対象範囲内の全サービス・全機能をスキルにまとめ、公式 docs を毎回確認しなくて済む状態にする。Claude Code / Codex / OpenCode が機能を使えないことが最大の懸念。
- 深さ: 対象範囲内の全サービスを深層スキルで網羅する。索引スキル `azure-services-index` は導線で、深層スキルの代替にしない。
- 1 スキル = 1 用途領域（`cloudflare-*` と同じく用途別に分割）。

### 2.2 スキル一覧（41 スキル）

計画の 27 スキルと、Phase 0 で新設を提案し 2026-12-02 にユーザーが全件採用した 14 スキル。名前は公式 Agent Skills（`microsoft/azure-skills` / `microsoft/skills`）、Codex / OpenCode の組み込みスキル ID、本リポジトリ既存スキルとの完全一致の衝突が 0 件（`a_name_check.py`。`official_names=213 builtin_ids=8 repo_skills=191 planned=41 collisions=0 near=3`）。
近接 3 件: `azure-storage-account` と `azure-storage`、`azure-ai-search-services` と `azure-ai`、`azure-storage-solutions` と `azure-storage`。
公式側に実在するため名前に使わない 11 名: `azure-ai` / `azure-compute` / `azure-storage` / `azure-kubernetes` / `azure-messaging` / `azure-deploy` / `azure-diagnostics` / `azure-kusto` / `azure-reliability` / `microsoft-foundry` / `entra-app-registration`。

| 区分 | スキル |
| --- | --- |
| 索引 | `azure-services-index` |
| 計画の波 1 | `azure-cli-azd` / `azure-bicep-arm` / `azure-rbac-identity` / `azure-functions-host` / `azure-app-service-swa` / `azure-container-apps-acr` / `azure-storage-account` / `azure-sdk-js` / `azure-sdk-python` / `azure-sdk-rust` |
| 計画の波 2 | `azure-cosmos-db-nosql` / `azure-sql-relational`（Azure SQL・PostgreSQL・MySQL） / `azure-service-bus-events`（Service Bus・Event Hubs・Event Grid・Relay・Web PubSub・SignalR） / `azure-monitor-insights` / `azure-foundry-models` / `azure-foundry-agents` / `azure-networking` / `azure-aks` / `azure-governance-cost` / `azure-key-vault-security` |
| 計画の波 3 | `azure-ai-search-services` / `azure-virtual-machines` / `azure-apim-integration` / `azure-terraform` / `azure-architecture` / `azure-analytics` |
| 新設（14） | `azure-machine-learning` / `azure-communication-services` / `azure-redis` / `azure-app-dev-services` / `azure-backup-recovery` / `azure-migrate-transfer` / `azure-storage-solutions` / `azure-developer-tools` / `azure-health-data-services` / `azure-service-fabric` / `azure-enterprise-workloads` / `azure-native-isv` / `azure-specialized-services` / `azure-databricks` |

新設 14 スキルの中身（`phase0-A.md` 4.2 節）:

| スキル | 含めるサービス |
| --- | --- |
| `azure-machine-learning` | Machine Learning、Data Science VM、Open Datasets |
| `azure-communication-services` | Communication Services（部分退役あり） |
| `azure-redis` | Azure Managed Redis（Azure Cache for Redis は退役告知のため索引のみ） |
| `azure-app-dev-services` | App Configuration、Maps、Notification Hubs、Fluid Relay、Service Connector |
| `azure-backup-recovery` | Backup、Site Recovery、Resiliency in Azure（旧 Business Continuity Center）、Chaos Studio |
| `azure-migrate-transfer` | Azure Catalyst（旧 Azure Migrate）、Migration hub、Resource Mover、Data Box、Data Box Gateway、Import/Export、Storage Mover |
| `azure-storage-solutions` | NetApp Files、Elastic SAN、Managed Lustre |
| `azure-developer-tools` | App Testing（Load Testing + Playwright Workspaces）、DevTest Labs、DevTest offer、Jenkins、`/azure/developer` のうち言語 SDK 以外 |
| `azure-health-data-services` | Health Data Services（FHIR / DICOM / Events）、Health Bot |
| `azure-service-fabric` | Service Fabric |
| `azure-enterprise-workloads` | SAP on Azure、Large Instances、Oracle on Azure、Nutanix Cloud Clusters |
| `azure-native-isv` | Azure Native ISV Services（Datadog / Elastic / Confluent 等 10 行） |
| `azure-specialized-services` | Quantum、Planetary Computer、Microsoft Discovery、Data Manager for Energy |
| `azure-databricks` | Azure Databricks（原本は公開ミラーの無い tier 2 のため機械生成のみ） |

### 2.3 割り当ての規則

割り当ての正は `$Z/data/` の表（サービス `assign.tsv` 376 行、REST `assign_providers.tsv` 588 行、az `assign_az.tsv` 290 行、SDK `assign_sdk.tsv` 972 行、RBAC `assign_rbac_ops.tsv` / `assign_rbac_roles.tsv`、結合表 `assign_kind.tsv`）。`check_coverage.py assign` で孤児 0・重複 0・余剰 0（exit 0）を確認済み。

- サービス: docs パスの接頭辞 → スキル名の順序付き規則で、最初に当たったものを採る（長い接頭辞を先に書く。`a_assign.py`）。376 サービス行の内訳は、計画のスキル 170 / 新設 54 / OUT 152。
- REST: spec ディレクトリ単位。同じディレクトリに複数スキルの製品が同居するものは spec パス接頭辞で上書きする（例: `cognitiveservices/data-plane` → `azure-ai-search-services`、`.../OpenAI*` → `azure-foundry-models`、`ai/data-plane/AIAgents`・`AIProjects` → `azure-foundry-agents`、`resources/.../Microsoft.Authorization/policy` → `azure-governance-cost`、`compute/.../Microsoft.ContainerService` → `azure-aks`）。
- az: トップレベルグループ単位。`network`（1,447 コマンド）等の巨大グループはスキル内でサブグループ単位のページに分ける。
- SDK: 一覧の担当（`list_owner` = `azure-sdk-<lang>`）とサービス固有 samples の担当（`samples_owner`）の 2 列。`azure-sdk-*` は共通パターン（Identity・クライアント構築・retry / pagination / LRO・パッケージ命名・パッケージ一覧）を担当し、サービス固有の呼び出し例は各サービススキルの samples に 3 言語で置く。
- RBAC: 名前空間 → スキルは REST の割り当てから引き、ロールはそのロールの providers 列の名前空間の担当スキルの集合（317 ロールが複数スキルにまたがり、各スキルに載せる。2026-12-02 のユーザー決定）。担当の無いロール（`Reader`・`App Compliance Automation Reader`）は `azure-rbac-identity`（コーディネーター決定）。
- 宣言した共有: `Microsoft.Authorization` は 3 スキル、`Microsoft.Cache` は退役側の OUT と `azure-redis`。
- 境界の判断: Defender for Cloud → `azure-key-vault-security`。Azure Policy（machine configuration を含む）・管理グループ・Resource Graph → `azure-governance-cost`。Container Instances → `azure-container-apps-acr`。Batch / CycleCloud / HPC → `azure-virtual-machines`。Data Factory → `azure-analytics`。Logic Apps → `azure-apim-integration`。Entra は managed identities・workload ID・identity platform（アプリ登録）だけ `azure-rbac-identity`、他の `/entra/**` は OUT。Managed DevOps Pools は Azure DevOps と同じく OUT。
- Agent Grid（"Azure Agent Grid is a network security capability that protects AI agents ..."）は `azure-networking` の `other-services` に移した（コーディネーター決定、2026-12-02）。この結果 `azure-foundry-agents` の手書きガイドは 0 ページで、機械生成のみのスキル。
- 手書きガイドの担当（コーディネーター決定）: `/kusto`（KQL リファレンス）→ `azure-monitor-insights`。`/azure/developer/{javascript,python,rust}` → 各 `azure-sdk-*`、その他の `/azure/developer` → `azure-developer-tools`（Java / Go の SDK ページ 26 は除外）。
- `confirm` 付き（推定を含む）の割り当てが 26 サービス行ある（Bot Service、SRE Agent、Managed Cassandra、ARO、Automation、Defender EASM、Azure Copilot、China / Government、Connector Namespace、Adaptive Virtual Patching、compliance、education-hub ほか）。個別の確認はまだ（10 章）。

### 2.4 対象外とその理由

| 対象外 | 理由・決定 |
| --- | --- |
| Microsoft 365・Power Platform・Dynamics・Fabric・Purview・Sentinel・Defender XDR・Azure DevOps・Azure Stack / Azure Local / Arc / IoT 全般・Operator Nexus・AVS・Windows 365・Azure Virtual Desktop・ゲスト OS の構成・認定試験・Learn トレーニング、Entra のテナント管理（Conditional Access / PIM / ID Governance / External ID） | 計画の確定方針。全スキル完了後の Phase 5 でユーザーに確認して追加を判断する。`windows-*` の IT-pro 除外と揃える |
| ARM テンプレートリファレンス（`/azure/templates`、44,330 ページ） | コーディネーター決定（2026-12-02）。REST の表と `azure-bicep-arm` の担当範囲で代替し、索引に URL を置く。`bicep-types-az`（MIT）から生成できるが未見積もり |
| 自動生成に近い一覧ページ（`security-controls-policy`、release notes、version history、`/policy-reference` の 33 ページ、`guest-configuration-baseline*`、`azure-sdk-library-package-index`） | コーディネーター決定（2026-12-02 の 2 回）。転記しない。`tables-features` は生成物と確認できないため残す |
| `/stream-analytics-query`（122 ページ） | 原本が公開ミラーの無い `azure-reference-other-pr`（tier 2）のため転記しない。機械生成・索引の担当は `azure-analytics` のまま |
| T-SQL（SQL Server 一般の T-SQL リファレンス、`/sql` の 99 ページ） | ユーザー決定（2026-12-02）。`/sql` は Azure SQL として割り当て済みのページのみ収録し、結果として追加 0・除外 99 |
| C# / Java / Go のコード | ユーザー決定（2026-12-02）。SDK の対象言語は JS/TS・Python・Rust。CLI・PowerShell・Bicep・JSON・YAML・KQL 等は残す。Go は Learn Markdown で改行が落ちる欠陥もある |
| 退役済み・deprecated のサービス、dead-link | OUT（索引に退役文 1 行） |
| 退役告知のあるサービス 13 件（Azure Blueprints・Spring Apps・Dev Box・Deployment Environments・Lab Services・Data Share・Cloud Services (extended support)・Azure Cache for Redis・Automanage・Dedicated HSM・Custom Vision ほか） | ユーザー決定（2026-12-02）。索引のみ（退役日・移行先・公式告知文を `azure-services-index` に載せる） |
| tier 2 サービスのガイド本文 | ユーザー決定（2026-12-02）。機械生成だけで作り、ガイドは URL と見出しのみ（3.1 節） |

## 3. 出典・pin・ライセンス

### 3.1 ライセンスの tier

Learn の Terms of Use（既定）は "personal and non-commercial use" だけを許し、改変・再配布を禁じる。ただし同じページに "Certain documentation may be subject to explicit license terms separate from the terms contained here. To the extent the terms conflict, the explicit license terms control." とあり、明示ライセンスのある原本はそれが優先する（`phase0-B.md` 1.2 節。https://learn.microsoft.com/en-us/legal/termsofuse 、`updated_at` 2025-05-12）。
tier はページの frontmatter `original_content_git_url` が指す原本リポジトリで決める（`-pr` を除いた名前が MicrosoftDocs の公開リポジトリ一覧 688 件にあれば公開ミラーあり）。

| tier | 条件 | 件数（376 サービス） | 決定（2026-12-02） |
| --- | --- | --- | --- |
| 1 | 原本に公開ミラーがある（文書 CC BY 4.0・コード MIT。azure-docs / azure-compute-docs / azure-dev-docs / azure-monitor-docs / sql-docs / azure-docs-cli 等） | 210 | 転記する。各スキルに `LICENSE.md`（CC BY 4.0 + MIT）を置き、SKILL.md に出典節を置く |
| 2 | 公開ミラーなし（AKS、Foundry / AI Search / ML、Cosmos DB、Key Vault、PostgreSQL、ACR、Defender、Architecture Center、Databricks 等） | 113 | **ユーザー決定: 機械生成だけで作る**（REST spec・az・SDK・RBAC）。ガイドは URL と見出しのみ。docs 索引（45 サービス・161 ページ）は `azure-services-index` に置く |
| 3 | `entra-docs`（`LICENSE` ファイルは MIT、README / ThirdPartyNotices は CC BY 4.0 + MIT で食い違う） | 21 | **ユーザー決定: 厳しい方に合わせて転記**し、CC BY 4.0 と MIT の両方を表示する |
| — | Terraform azurerm provider の docs（MPL-2.0） | — | **ユーザー決定: 該当ページに MPL-2.0 の表示を付けて転記**（`LICENSE.md` に MPL-2.0 全文と該当ページの一覧） |
| 空欄 | tier を決められなかったもの | 32 | 対象内では Health Bot の 1 件だけ。見積もりでは tier 2 として扱った（未確認） |

- 件数は `phase0-summary.md` 2 章（376 サービス、entra は tier 3）。`phase0-B.md` の冒頭表（378 サービス、tier 2 が 112）は part A の確定前の値で、置き換え済み。`decisions.md` の「378 サービス中 112」も同じ古い値。
- 機械生成の元はいずれも MIT か CC BY: `Azure/azure-rest-api-specs`・`Azure/azure-cli`・`Azure/azure-cli-extensions`・SDK 3 言語・`Azure/bicep`・`Azure/azure-dev` は MIT。RBAC の元の `MicrosoftDocs/azure-docs` と az リファレンスの `MicrosoftDocs/azure-docs-cli` は CC BY 4.0。
- 公開ミラーの SHA は Learn の `git_commit_id` と一致する（標本 9/9 件。手書きガイドの取得では 60 件の標本ですべて raw.githubusercontent.com が 200）。
- 公開ミラーが見つからない原本（2026-12-02、`gh api` で 404）: `azure-aks-docs` / `azure-ai-docs` / `nosql-docs` / `azure-security-docs` / `azure-databases-docs` / `azure-management-docs` / `defender-docs` / `architecture-center` / `azure-docs-rest-apis`。手書きガイドの取得ではさらにページ単位で `azure-policy-autogen-docs`・`azure-docs-archive-pr`・`architecture-center-pr` 等由来の 192 ページを tier 2 として落とした（unit v8）。
- `LICENSE.md` の書式（`layout.md` §7）: (1) Microsoft Learn / MicrosoftDocs の文書 CC BY 4.0（帰属と変更の記載。変更は抜粋・再構成、Learn のマークアップ除去、C# / Java / Go のコードを外したこと、Adapted 行）、(2) MIT 全文、(3) azurerm docs を含むスキルだけ MPL-2.0 全文、(4) tier 3 を含むスキルは CC BY 4.0 + MIT の両方。41 スキル分を `make_license.py` が生成する（SDK 3 スキルは `out/gen7/_license-only/`）。SKILL.md の末尾に日本語の「出典とライセンス」節を置き `LICENSE.md` へリンクする。

### 3.2 Learn ページの取得方式

- **en-us のみ**（`ja-jp` は `ms.translationtype: MT` の機械翻訳）。取得器 `a_fetch.py` / `guide_fetch.py` は learn.microsoft.com の en-us 以外の URL を拒否する。User-Agent は汎用の `Mozilla/5.0 (docs-research)`。
- **`Accept: text/markdown` ヘッダー**で en-us ページを `curl` する。標本 28 ページすべてが `text/markdown; charset=utf-8`。`?accept=text/markdown` クエリも同じ本文（27/28 がバイト一致、残り 1 件は版リンクにクエリが混入しただけ）。
- 転記の取得元は Learn の Markdown（`[!INCLUDE]` 展開済み）とし、版の固定と照合は公開ミラーの原本（`git_commit_id`）で行う（コーディネーター決定、2026-12-02）。理由: 公開ミラーの原本は `[!INCLUDE]` 19 件・`:::code` 9 件が未展開で、5 ページ中 2 ページでフェンス数が Learn Markdown より少ない。
- 表・見出しを含むページだけ HTML も取得し、`<br>` の連結と H1 の不一致を復元する（全ページの HTML 取得はしない）。
- `llms.txt` は無い（`/llms.txt` → 302 → `/en-us/llms.txt` 404）。カテゴリ一覧は docset ごとの `toc.json`（ページ frontmatter の `toc_rel` から決まる）。
- サーバー側の切断は無い（REST Storage Accounts - Create 412,526 B、`az storage account` 149,467 B を 1 回で取得）。100K 字で切れるのは WebFetch の制限。WebFetch の要約は verbatim の根拠にしない。
- 並列度: learn.microsoft.com へ 970 リクエストで 429 / 503 は 0 件。既定は 4 並列・投入間隔 0.25 秒、8 並列も実測で問題なし。本番の取得（Markdown 15,515 + HTML 7,340 リクエスト、その後の追加分を含む）も 429 / 503 は 0 件、約 3.9 req/s。`a_fetch.py` は 429 / 503 を 1 件受けると投入を止めて exit 3。
- 版の混ざるページは `?view=` を必ず指定する（コーディネーター決定）。Data Explorer は既定の moniker が `microsoft-fabric` のため `?view=azure-data-explorer` を付けて 252 ページを取り直した。

整形（`clean_page.py`、手書きガイドは修正版の `guide_clean_page.py`）の手順:

1. YAML frontmatter（約 55 行。`git_commit_id` / `updated_at` / `original_content_git_url` / `source_path` / `monikers` / `toc_rel` 等）を本文から外し、`<out>.meta.json` に保存する。
2. H1 末尾の ` - <docset> | Microsoft Learn` を除く（`--html` 時は記事の `<h1>` に置換）。
3. タブ見出し `# [Portal](#tab/azure-portal)` を `**Portal**` に、タブ群を閉じる `---` を `<!-- tabs-end -->` にする。
4. zone pivot は `--pivot` で選ぶか、無指定ならマーカー `<!-- pivot: x -->` に。moniker は `--moniker` で選ぶか `<!-- moniker: x -->` に。
5. Note / Tip / Important / Warning / Caution の単独行ラベルを `**Note**` 等にする（Important / Warning / Caution は常に残す）。
6. `## Other Supported Versions` 節を削除し、`accept=text/markdown` 入りのリンクからクエリを除く。az の Global Parameters は `--dedupe-global-params` で 2 個目以降を削除。
7. 相対リンクと `/en-us/` リンクを canonicalUrl 基準で絶対 URL にする。ゼロ幅文字を削除。
8. `--html` 指定時は HTML の `<td>` 内の `<br>` を前後の断片で探して Markdown の表セルに戻し、コードの改行が落ちたブロックを HTML の `<pre>` で置き換える。
9. 長いページ（400 行超）は `split_sections.py` で見出し単位の行範囲索引（`.sections.tsv`）を作る。

既知の欠陥:

- 表セル内の `<br>` が区切り無しで連結される（例 `minLength: 3maxLength: 24`）。unit v8 の全件整形で復元 23,715 か所、戻せないもの 4,639 か所。戻せないページは HTML の写し（`<name>.html`）を入力の隣に置き、目視確認の一覧 `pages-v8/_manual_review.tsv` に載せた。検査器は `<br>` の欠落を検出できない。
- Go のコードは改行が落ちて行が結合する（`//` コメントが後続コードを飲み込む）。Go は対象外。Go 以外でも結合したブロックがあり（`json` 116 ブロック等の計測は HTML のあるページだけの下限）、HTML のあるページは `<pre>` で 530 ブロックを復元した。
- Markdown の H1 は記事の `<h1>` ではなく `<title>`（標本 18/28 で不一致）。
- Document Intelligence 等は `?view=` を変えても全版の `::: moniker` ブロック入りで返る（`--moniker` で選ぶ）。
- コールアウトの終わりの印が無い（HTML の 80 件中 8 件が 2 段落以上・リスト・コードを含む）。HTML のあるページはその範囲に従う。
- 転送先が Markdown でないページ 4 件（techcommunity 1、GitHub のサンプル 3）は `not-fetched`。転送で同じ記事に着く 121 ページは `duplicate`。

### 3.3 機械生成の出典と pin（2026-12-02 取得）

| 対象 | pin | 備考 |
| --- | --- | --- |
| REST spec | `Azure/azure-rest-api-specs` `main` の commit `c3502379990ac2bf75ebc51f71327a817efa3f39`（2026-12-01T09:58:38-05:00） | 現行のリリースタグは無い（`git ls-remote --tags` は古い 4 本のみ）。sparse clone で `specification/**/{resource-manager,data-plane}/**/*.json`・`readme.md`・common-types・synapse/common。各 operation の版は api-version で示す |
| az CLI リファレンス | `MicrosoftDocs/azure-docs-cli` `e3f9c4ae51ac3f475479deb861b387b115ef43ae`（2026-12-01T12:46:29Z）の `docs-ref-autogen/Latest-version/latest/**.yml` | コア 2.94.0 + 拡張。照合の正は docs 側（拡張も同じ形式で取れる） |
| az CLI 版 | `Azure/azure-cli` タグ `azure-cli-2.94.0`（`eb893a4d4bcc98cd156e451234bc7ffe3bf4bd84`、release 2026-11-30T23:33:41Z） | 版の表示用。オフラインのコマンド表（`az_dump.py`）は venv の 2.94.0 から |
| az 拡張の版 | `Azure/azure-cli-extensions` の `src/index.json`、commit `3ae4566e41ea22ae78aad20540161a93b8d111a6` | 参照のみ |
| RBAC | `MicrosoftDocs/azure-docs` `4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0`（2026-12-01T09:20:14-06:00）の `articles/role-based-access-control/`（`built-in-roles/<category>.md` 19 ファイル、`permissions/<category>.md` 18 ファイル） | `az role definition list` / `az provider operation list` はログインが要るため使わない |
| Terraform azurerm provider docs | `hashicorp/terraform-provider-azurerm` タグ `v5.15.0`（`78bd7e69c273b4017d85e135a61445218ea1935c`、release 2026-11-24T00:29:13Z）の `website/docs/**` 1,672 ファイル（210,219 行） | MPL-2.0 |
| Bicep | `Azure/bicep` タグ `v0.49.2`（`b34271ac51d820e7d448555fe7a6c1dbdb9e82c8`、release 2026-11-06） | 版の記録のみ |
| azd | `Azure/azure-dev` タグ `azure-dev-cli_1.40.0`（`f4b6582b40342f6e546442db8003bb3e7142da81`、release 2026-11-25） | 版の記録のみ |
| SDK | パッケージ単位のタグ（JS `@azure/<pkg>_<ver>`、Python `<pkg>_<ver>`、Rust `<crate>@<ver>`）。core / identity の最新 stable で pin（例 JS `@azure/identity` 4.14.1、Python `azure-identity` 1.27.0、Rust `azure_identity` 1.0.0） | リポジトリ全体のリリースタグは無い。HEAD（2026-12-01）: JS `d41ccb1ac9c4783983efb1f8931976c7efe0d06b`、Python `fa4e5c42cc1458b2aaa6652be9b7b222d8f1ba50`、Rust `5923a27c1102c31b24aa20c147415ec8ef3cfca1` |
| Rust の成熟度 | GA（≥ 1.0）は `azure_core` / `azure_identity` / `azure_storage_blob` / `azure_storage_queue` / `azure_data_cosmos` / `azure_security_keyvault_{secrets,keys,certificates}` / `azure_core_amqp` / `typespec*` 等の 18 crate。`azure_messaging_eventhubs` は 0.16.0、`azure_messaging_servicebus` は未公開（`publish = false`）、mgmt は `azure_resourcemanager_keyvault` 0.1.0 のみ | docs.rs は版付き URL で取得可。Rust で書けないサービスの samples は「Rust SDK なし（2026-12-02 時点）」と明記し、REST 呼び出しの例は作らない |
| Learn ページ | 取得日（2026-12-02）と各ページの `git_commit_id` で pin | tier 1 は公開ミラーで同じ SHA を開ける。非公開リポジトリの SHA は開けない旨を Notes に併記 |
| tier 2 の docs 索引 | Phase 0 で保存した `toc.json`（`$Z/data/toc/`、314 件、2026-12-02 取得） | ページ本文は取得も転記もしない |

- 計画書にある古い観測値（az 2.92.0 / azd 1.37.3 / azurerm v5.14.0）は Phase 0 で上の値に置き換えた。
- REST の対象版の規則（readme 規則、`phase0-B.md` 2.1 節）: 各 unit の `readme.md` の tag（`yaml $(tag) == '<tag>'` の `input-file:`）を読み、(1) stable tag = input-file がすべて `stable/` の tag のうち既定 `tag:` が stable ならそれ、無ければ最大 api-version を含む tag の全 operationId、(2) preview tag = `preview/` を含む tag のうち最大 api-version が stable tag より新しいもの（既定 tag 優先）で、stable tag に無い operationId だけを preview-only として収録、(3) それ以外（旧版にだけある operationId）は落とす（4,511 件）。readme の tag が読めない 5 unit はディレクトリ規則で代替。operationId は unit 間で重複する（1,524 種）ため、照合は (spec_path, operationId) 単位。
- REST の件数（`rest_inventory.py`）: 588 spec unit / 468 provider。収録対象 23,325 operation（stable 18,126、preview-only 4,866、stable-in-preview-tag 333）、定義 38,630。OUT を除いた生成物は 406 unit・16,830 operation・39,775 型（`out/gen7`）。
- az の件数（`az_inventory.py`）: 14,325 コマンド（コア 6,238、拡張のみ 8,087、両方 388）、トップレベル 290 グループ（拡張のみ 189）、拡張 214 個。生成物は 220 グループ・10,492 コマンド・例 13,232。
- RBAC の件数（`rbac_inventory.py`）: 組み込みロール 507、provider 152、operation 18,074（Action 14,634 + DataAction 4,032）。索引 `built-in-roles.md` の GUID は 505 で、節にだけある 3 件と索引にだけある 1 件の原文の不整合がある（照合はロール節を正とする）。生成物は provider 107・operation 15,629・ロール 507。
- 索引: 376 サービス（GA 279 / retiring 13 / partial-retiring 2 / preview 1 / retired 56 / deprecated 2 / dead-link 23）、tier 2 の docs 索引 45 サービス・161 ページ・61,131 エントリ。

## 4. 生成器と検査

**生成器・検査ツールの作業場所は `_/tools/azure/tools/`（gitignore 済み、約 1 MB・Python / シェル 70 ファイル）。2026-12-11 時点で、これらと小さな決定表はリポジトリ直下の `tools/azure/` に保管する（別の PR。`_/tools/azure/` と同じ構成で、復元方法は `tools/azure/README.md`）。** 復元するには `tools/azure/` を `_/tools/azure/` へ写す。取得データ（整形済みの Learn ページ・pin した spec の写し・`toc.json` 等）と生成物・unit（`out/gen*`・`out/units-*`・`out/guides-units-*`）は保管しないため、3 章と本章の手順で取得・生成し直す。
多くは AWS（`_/tools/aws/tools/`）・GCP（`_/tools/gcp/`）の同名ツールを複製して Azure 用に変えたもの。

### 4.1 生成ページの書式（`layout.md` v1.8 の要点）

- スキルの中身: `SKILL.md`（frontmatter 3 キー）、`LICENSE.md`（全 Azure スキルに必須）、`references/<guide-category>/`（手書き、1 スキル 22 カテゴリ以下）、`references/rest/<unit-slug>/{README.md,operations-N.md,types-N.md}`、`references/cli/<group>/<page>.md`、`references/rbac/{<provider-slug>.md,roles-N.md}`、`references/azurerm/<kind>/<name>.md`（`azure-terraform` のみ）、`azure-services-index/references/{<hub-category>,docs-index}/`。
- 予約カテゴリ名 `rest` / `cli` / `rbac` / `docs-index` / `azurerm` は機械生成専用。
- `<unit-slug>`: spec の `spec_path` から plane の区切り（`resource-manager` / `data-plane`）を除いた各セグメントを小文字化し `.` `_` を `-` に置き換え、先頭のサービスディレクトリと重複する語を省いて `-` で連結、data-plane は末尾に `-data-plane`。全 588 unit で一意。
- ページ共通: frontmatter は `source:` 1 キーのみ（pin した GitHub blob URL か Learn の en-us URL）。H2 は `## Signature / Usage` → `## Options / Props` → `## Notes` → `## Related` のみ。本文は英語、原典の説明文は 1 行に畳んで verbatim。`|` は `\|`、コードスパン外の `<` `>` はエスケープして `<placeholder>` を残す。`## Notes` の先頭に `- Source: <URL> (<識別子>, retrieved 2026-12-02)`、生成ページは続けて `- Generated from <原典> by a script; ...`。`## Related` は同じスキル内の相対リンクのみ。
- REST `operations-N.md`: `### \`<operationId>\`` ごとに要求行・api-version・preview の別・summary / description・long-running（final-state-via）・pageable（nextLinkName / itemName）・その他の `x-ms-*`・パラメーター表（`$ref` を解決）・Responses 表（`default` を含む）。`x-ms-examples` の JSON は載せない。
- REST `types-N.md`: unit の operation から到達する型だけ。プロパティ表と enum の値表。common-types は 1 回だけ展開。
- az: サブグループ単位のページ。コアと拡張の同名 388 コマンドは `### az <command>` の下に `#### Core (Azure CLI 2.94.0)` と `#### Extension` を並べる。例は help の examples を verbatim（`azurecli` フェンス）。
- az の破壊的・権限の広い例: 例は verbatim のまま、`## Notes` に `- Caution: some examples on this page are destructive or grant broad access and are kept as published: <種類>: <コマンド>, ...` の 1 行を自動で出す（`--yes` / `-y`、`az group delete`、`--public-access blob|container` / `--allow-blob-public-access true`、`az role assignment create` に Owner / Contributor）。生成物では 72 ページ。
- RBAC: provider の operation 表（verbatim、fence なし・`- No official example:` 行）と、ロールの権限表 + ロール定義 JSON（verbatim）。
- azurerm: 1 ファイル 1 ページで転記し、frontmatter を外す・見出しを 1 段下げる・リンクの変換・Markdown 書式の正規化（文言とコードブロックは変えない）を `## Notes` の `- Changes:` 行に書く。原本に例の無い `d/nat_gateway` の 1 件は `r/nat_gateway` の例を `Snippet taken from <URL>` 付きで借りる。
- fence（2026-12-02 のユーザー決定。規約は PR #1506）:

| ページ | fence |
| --- | --- |
| REST `operations-N` | `Generated example (not in the official docs): the request line of \`<operationId>\`, built from the OpenAPI path, method and \`api-version\` of the spec; no values or body.` の行 + `http` フェンスに `METHOD path[?api-version=<info.version>] HTTP/1.1` の 1 行だけ |
| REST `types-N` | ページの型の 1 つを OpenAPI ファイルから行番号付きで verbatim に抜く（`Snippet taken from <blob>#La-Lb (definition \`X\`, ...)`） |
| az | 各コマンドの syntax（`text`）と help の examples（`azurecli`）を verbatim |
| RBAC roles | ロール定義 JSON（verbatim） |
| RBAC provider・`azure-services-index`（docs-index を含む） | fence なし。`## Notes` に `- No official example: <理由>` |
| azurerm | 原典の例を verbatim（上記の借用 1 件を除く） |
| 手書きガイド | `gcp-architecture` と同じ例外。公式ページ自身にコードがある場合だけ載せ、無ければ `- No official example: the source page has no code example.` |

### 4.2 機械生成のパイプライン（端から端まで）

前提: 次の 5 つの入力を pin どおりに用意する。**2026-12-11 時点で `$S` の clone は掃除で壊れている**（`specs/` は空、`docscli/` `azdocs/` `azurerm/` は `.git` が不完全で git リポジトリとして読めない、`cliext/` は空）。durable なのは spec の写し `$Z/data/specs-pinned/specs`（約 3.0 GB、`git rev-parse HEAD` = pin を確認済み）だけで、再生成には残りを取り直す必要がある。

| `$S` の場所 | 中身 | 取り方（`phase0-B.md` の記録と `gen_all.sh` の検査から） |
| --- | --- | --- |
| `specs/` | `Azure/azure-rest-api-specs` @ `c3502379…` | Phase 0 は `git clone --depth 1 --filter=blob:none --sparse` で取得（当時の `main` が pin）。`main` が進んだ後の取り直し方は未確認。`$Z/data/specs-pinned/specs` の写しでも可 |
| `docscli/` | `MicrosoftDocs/azure-docs-cli` @ `e3f9c4ae…` | clone 方法の詳細は未確認。`gen_all.sh` は `git rev-parse HEAD` が pin であることだけを確かめる |
| `azdocs/` | `MicrosoftDocs/azure-docs` @ `4609470f…`（`articles/role-based-access-control/`） | 同上（未確認） |
| `azurerm/` | `hashicorp/terraform-provider-azurerm` @ `78bd7e69…`（`website/docs`） | 同上（未確認） |
| `cliext/index.json`・`cliext/sha.txt` | `Azure/azure-cli-extensions` の `src/index.json` と、その commit SHA（`3ae4566e…`）を書いたファイル | 取り方の記録は未確認 |

`gen_all.sh` と `run_checks.sh` には `$Z` と `$S` の絶対パスが直書きされている。別の場所・別のセッションで動かすときは書き換える。

```bash
# 生成（OUT は空か存在しないディレクトリ。既存の out/gen* は再利用しない）
bash "$Z/tools/gen_all.sh" "$Z/out/gen8"            # 既定: REST_FENCE=request-line, OPS_FENCE=none
# 中身: gen_rest.py → gen_az.py（--ext-index cliext/index.json --ext-sha）→ gen_rbac.py → gen_index.py → gen_azurerm.py
#       → make_license.py、最後に OUT/PINS.md を書く
# 検査（npx を使うので sandbox の外で実行）。結果は OUT-checks/ に保存
bash "$Z/tools/run_checks.sh" "$Z/out/gen8"
```

`run_checks.sh` の中身: `check_skills.py`（`--old-names --require-license --doc-tiers data/services.tsv --allow <check_allow.tsv + check_allow_generated.tsv> --specs --rest-ops data/rest_ops.tsv --az-commands data/az_commands.tsv`）、スキルごとの `check_coverage.py {rest,az,rbac}`、`check_coverage.py assign`、`check_gen_counts.py`、`check_placeholders.py`、`check_links.py`、`secret_feed.py | secret_gate.py`、`npx -y markdownlint-cli2`。

gen7 の結果（`out/gen7.run_checks.txt`）:

```text
check_skills exit=0
check_coverage runs 106 failing 0
check_coverage assign exit=0
check_gen_counts exit=0
check_placeholders exit=0
check_links exit=0
secret_gate exit=1
markdownlint exit=0
checks exit=0
```

`secret_gate exit=1` は要確認のヒット（azurerm の例の秘密情報らしい値）があるという意味で、そのヒットはすべて保留の unit に入っていることを `mark_held_units.py` で確かめてある（5.3 節）。

unit 計画:

```bash
python3 -I "$Z/tools/plan_units.py" <gen root> <repo の skills/（読むだけ）> <out dir> <skill> ...
python3 -I "$Z/tools/mark_held_units.py" GEN_ROOT PLAN_TSV HELD_TSV OUT_PLAN_TSV OUT_HELD_LIST [SECRET_GATE_TXT]
python3 -I "$Z/tools/simulate_units.py" <gen root> <repo skills dir> <units dir> <open PR name-only list> ... -- <skill> ...
```

- `plan_units.py`: 機械生成ページを PR 単位（`<skill>-m<n>.txt`、1 行 1 ファイル）に分ける。上限 4,350 行 / 328,000 バイト（4,500 / 340,000 から部分版 SKILL.md の予約 150 行 / 12,000 バイトを引いた値）。LICENSE.md は機械生成の最初の unit に数える。
- `mark_held_units.py`: 保留中の値（`data/secret_held.tsv`、値の sha256 のみ）を含むページのある unit に `held_for_secret_review` を、保留の unit のページへ相対リンクする unit（推移的）に `blocked_by_held` を付ける。
- `simulate_units.py`: main の現状 + 各 PR を順に足したとき、各時点でページ内の相対リンクがすべて解決するかを確かめる（ファイルは書かない）。units-v7 で `unresolved links total 0`。
- `unit_tree.py build <unit> <worktree>` / `unit_tree.py check <unit> <worktree> [--base <rev>]`: 1 unit を worktree に組み立て・検査する（issue テンプレート m2 が使う。検査の内容は 4.4 節、保留 unit の拒否は 5.3 節）。
- 起票用の索引 `out/units-v7/FILING.tsv`（列: unit・skill・part・files・lines・bytes・depends_on・status）を作ったスクリプトは `tools/` に見当たらない（生成方法は未確認）。

### 4.3 手書きガイドのパイプライン

```bash
python3 -I "$Z/tools/guide_inventory.py" "$Z/data" "$Z/data/guides"
# → pages=16661 excluded=1648 dup_target=0 max_categories=22（unit v8）
python3 -I "$Z/tools/guide_fetch.py" md   "$S/guides/raw" "$Z/data/guides/_fetch_log.tsv"
python3 -I "$Z/tools/guide_fetch.py" html "$S/guides/raw" "$Z/data/guides/_fetch_log.tsv"   # Markdown のフェンス外に表があるページだけ
python3 -I "$Z/tools/guide_fetch.py" html-urls "$S/guides/raw" "$Z/data/guides/_fetch_log.tsv" "$Z/data/guides/_code_tab_nohtml_urls.txt"
python3 -I "$Z/tools/guide_fetch.py" clean "$S/guides/raw" "$Z/data/guides/pages-v8"
# → clean: pages=16661 statuses={'ok': 16344, 'duplicate': 121, 'excluded-tier2': 192, 'not-fetched': 4} manual_review=960 br_restored=23715 br_unrestored=4639 code_restored=530
python3 -I "$Z/tools/guide_page_tiers.py" "$Z/data/guides/pages-v8/_index.tsv" "$Z/out/guides-units-v8/_page_tiers.tsv"
python3 -I "$Z/tools/guide_units.py" "$Z" "$Z/out/guides-units-v8" 1.0 1.1 --mode scope --max-pages 30 --fill 0.9 \
  --raw-md "$S/guides/raw" --index "$Z/data/guides/pages-v8/_index.tsv"
# → skills=33 pages_in_units=16322 units=942 est_lines=3135131 est_bytes=219390229 skipped=559 units_over_cap=0
```

- 棚卸し: 担当が OUT 以外・tier 1 / 3 のサービスの `toc.json` を歩き、href を en-us の絶対パスに解決する（`?view=` 以外のクエリは落とす）。担当はページ単位で、全 376 サービスの docs_path との最長前方一致で決める（TOC の持ち主の tier を信用しない）。機械生成の担当（`/azure/templates`・`/rest/`・SDK の API リファレンス・RBAC の built-in-roles / permissions・az リファレンス）と Go のページを除く。カテゴリは TOC（docset）ごと、80 ページ以上は TOC の節で割り、1 スキル 22 以下。
- 2026-12-11 時点で `$S/guides/raw`（生の Markdown / HTML）は空。durable なのは整形済みの `$Z/data/guides/pages-v8/`（約 367 MB。`<skill>/<category>/<name>.md` + `.meta.json`、400 行超は `.sections.tsv`、`<br>` 未復元は `.html`、索引 `_index.tsv`）。unit の再計算（`--raw-md`）や再整形には再取得が要る。
- unit の詰め方: 出力の見積もりは「転記に残る部分（対象外言語の pivot・タブ・フェンス、画像、Next steps 等を除いた行）× 1.0（バイトは 1.1）+ 1 ページ 12 行 / 900 B」。比の根拠は試行 1 unit（ページごとの比 0.897〜1.427、合計 1.029 行 / 1.123 バイト）。上限は出力 4,350 行 / 328,000 B の 90%（3,915 行 / 295,200 B）と 30 ページ。スキルの最初の unit は LICENSE.md を予約に含める。
- 1 ページの目安（1,500 行 / 100,000 B）を超える入力は見出しの境目で行範囲に割った `part=k/n` 行にする。1 つのフェンスだけで目安を超える 5 行（`oversized-part`）は、フェンスを分割・省略せず 1 ページに載せる（コーディネーター決定）。
- unit TSV の列: seq・url・input_path・input_range・sections_index・target_path・category・readme_path・readme_action（create / append）・est_lines / est_bytes・clean_lines・scope_lines・fences・go_fences・tier_page・git_commit_id・source_repo・mirror_blob_url・updated_at・retrieved・view・h1_source・title_md・toc_title・description・flags（`no-code`、`dropped-code=N`、`part=k/n`、`br-unrestored=N`、`pivots=N`、`tier3`、`oversized-part`、`tag-check=N`）。**`input_path` は `$Z` の絶対パス**で、場所を移すと書き換えが要る。
- unit v8 の印の総数: no-code 6,999 / dropped-code 1,173 / tier3 325 / part 331 / oversized-part 5。

### 4.4 検査

| 検査 | 使い方 | 確かめること |
| --- | --- | --- |
| `guide_check_unit.py` | `python3 -I "$Z/tools/guide_check_unit.py" "$Z/out/guides-units-v8/<unit>.tsv" <clone の root> --strict-prose --check-skills` | 出力の各フェンスが入力に一字一句あるか、散文の各行が入力にあるか（`--strict-prose`）、C# / Java / Go が無いか、除外の Adapted 行、`source:` と Notes の `- Source:` の git_commit_id と日付、`- No official example:` 行の双方向、README の行、SKILL.md の対応表、ページ上限と unit 合計（`unit total`）、`check_skills.py` の実行（fail-closed） |
| `check_skills.py` | `python3 -I check_skills.py SKILLS_ROOT 'azure-*' --old-names <TSV> --require-license --doc-tiers <TSV> --allow <TSV> [--specs <spec root> --rest-ops data/rest_ops.tsv --az-commands data/az_commands.tsv]` | frontmatter 3 キーと name 規則、description（400 字・先頭 prefix・禁止 lead word 21 語・旧名が先頭 160 字）、`source:` と fence の規則（4.1 節の表）、Notes の `- Source: https://` 行の取得日と識別子、H2 の順序、Learn の混入物（`::: moniker` / `::: zone` / `#tab/` / `<!-- pivot:` / `<!-- tabs-end -->` / `\| Microsoft Learn` / `accept=text/markdown` 等）、en-us 以外の locale、スキルルート外のリンク、参照本文の日本語、LICENSE.md の必須表示、tier。REST の要求行は spec から作り直して 1 バイト単位で照合 |
| `check_coverage.py` | `python3 -I check_coverage.py {assign\|rest\|az\|rbac} DATA_DIR ASSIGN_TSV [SKILLS_ROOT SKILL]` | REST operation（(spec_path, operationId) 単位）・az コマンド・RBAC operation とロールの欠落、割り当ての孤児・重複・余剰 |
| `secret_gate.py` | **stdin で渡す**: `git diff --cached ... \| python3 -I "$Z/tools/secret_gate.py"` | Azure 用の規則（88 字 base64 の鍵、接続文字列、SAS 等）。rc 0 = clean、1 = 要確認、2 以上 = エラー。値は表示しない。許可リストは `data/secret_allow.tsv`（sha256 のみ） |
| `unit_tree.py check` | `python3 -I "$Z/tools/unit_tree.py" check <unit> <worktree>` | 前提 unit の存在、ページが gen7 とバイト一致、LICENSE.md・README・SKILL.md の対応、リンク、変更が `skills/<skill>/` だけ、`check_skills.py`（gen7 のフラグと `$Z/data/specs-pinned/` での再導出）、diff が 4,500 行 / 340,000 B 以下、`secret_gate.py`（stdin、空でないことを確認） |
| 自己テスト | `selftest_checks.py`、`selftest_gen_checks.py` | 注入した不良を exit 1 で検出し、正常系が exit 0 |

- `secret_gate.py` は引数のファイルを読まない。必ず stdin で渡し、空でない入力が届いていることと、既知の検出サンプルで exit 1 になることを確かめる。
- 照合ツールは CI（`.github/workflows/`）に含まれない。各 PR はマージの前に、手元の clone で `guide_check_unit.py --strict-prose`（手書き）または `unit_tree.py check`（機械生成）と `check_skills.py` を通す（AWS 波 1 と同じ）。**main の作業ツリーに対しては実行しない。**
- 計画書の検証方法の表にある `check_operations.py` / `check_cli.py` / `check_rbac.py` / `check_assignment.py` は、実際には `check_coverage.py` の各モードとして作った（その名前のファイルは無い）。

### 4.5 ツール一覧（`_/tools/azure/tools/`、docstring の先頭）

ほかに `markdownlint.jsonc`（リポジトリの設定の写し）、`guide_issue_template.md`（手書きガイドの issue テンプレートの原本）、`guide_issue_template.md.bak`（修正前の写し）、`backup/`・`bak/` がある。

| ファイル | docstring の先頭（原文） |
| --- | --- |
| `a_assign.py` | Azure のサービス → 担当スキルの割り当て表（assign.tsv）と、最終形の services.tsv を作る（Azure Phase 0 part A, item 4 / 6）。 |
| `a_assign_az.py` | az のトップレベルコマンドグループ（part B の az_groups.tsv、core + 拡張）を担当スキルへ割り当てる（Azure Phase 0 part A, item 4）。 |
| `a_assign_consistency.py` | サービスの割り当て（assign.tsv）と REST provider の割り当て（assign_providers.tsv）が食い違う行を列挙する（Azure Phase 0 part A, item 4）。 |
| `a_assign_providers.py` | REST リソースプロバイダー（part B の rest_providers.tsv の行 = provider × spec パス）を担当スキルへ割り当てる （Azure Phase 0 part A, item 4。計画の「provider 単位で取りこぼさないよう割り当て表に REST provider を含める」）。 |
| `a_assign_rbac.py` | RBAC の provider operations（part B の rbac_ops_by_provider.tsv、名前空間単位）と組み込みロール（rbac_roles.tsv）を 担当スキルへ割り当てる（Azure Phase 0 part A, item 4。計画: 各サービススキルの rbac/ にそのサービスのロールと権限を置く）。 |
| `a_assign_sdk.py` | SDK パッケージ（part B の sdk_packages.tsv: JS / Python / Rust）を担当スキルへ割り当てる（Azure Phase 0 part A, item 4）。 |
| `a_candidates.py` | Azure サービス棚卸しの候補一覧を作る（Azure Phase 0 part A, item 4 の第 1 段）。 |
| `a_code_parity.py` | learn の Markdown 本文と HTML 版で、コードブロックの中身（行数と正規化テキスト）を順に突き合わせる（Azure Phase 0 part A, item 1）。 |
| `a_fetch.py` | learn.microsoft.com (en-us) の URL 一覧を、並列度と投入間隔を指定して保存する取得器（Azure Phase 0 part A 用）。 |
| `a_hub_products.py` | Azure docs ハブ（learn.microsoft.com/en-us/azure/）の製品ディレクトリを、公開ミラーの index.yml と ライブページの Markdown 本文の両方から列挙して突き合わせる（Azure Phase 0 part A, item 4）。 |
| `a_landing_meta.py` | 各サービス候補の着地ページ（Markdown 本文）からフロントマターを読み、toc.json の URL を決める （Azure Phase 0 part A, item 4 の第 2 段）。 |
| `a_md_html_parity.py` | learn の Markdown 本文（Accept: text/markdown）と HTML 版で、構造要素の数を突き合わせる（Azure Phase 0 part A, item 1）。 |
| `a_name_check.py` | 計画中の azure-* スキル名と、公式 Agent Skills（microsoft/azure-skills・microsoft/skills）の name、 Codex / OpenCode の組み込みスキル ID、本リポジトリ既存スキルの name を機械的に突き合わせる（Azure Phase 0 part A, item 7）。 |
| `a_rename_quotes.py` | 改名（旧名 → 現行名）を述べる公式文を Markdown 本文から抜き出す（Azure Phase 0 part A, item 4 の old_names.tsv 用）。 |
| `a_retire_quotes.py` | 退役・非推奨の公式文を Markdown 本文から抜き出す（Azure Phase 0 part A, item 6）。 |
| `a_rp_page.py` | 「Resource providers for Azure services」ページ（Markdown 本文）から、リソースプロバイダー名前空間 → サービス名 / docs リンクの表を抜き出す （Azure Phase 0 part A, item 4 の照合元の 1 つ）。 |
| `a_scan_noise.py` | learn の Markdown 本文（Accept: text/markdown）に混入する非本文要素を数える（Azure Phase 0 part A, item 2）。 |
| `a_services.py` | Azure サービス一覧（services.tsv）を組み立てる（Azure Phase 0 part A, item 4 の第 3 段）。 |
| `a_toc_nodes.py` | learn の toc.json のノード数を数える（Azure Phase 0 part A, item 4）。 |
| `az_dump.py` | az コア（拡張なし）のコマンド表をオフラインで列挙する（Azure Phase 0-9 / 0-11 の az 照合の正）。 |
| `az_inventory.py` | az コマンドの棚卸し（Azure Phase 0-9）。MicrosoftDocs/azure-docs-cli の reference YAML（CC-BY-4.0、 `docs-ref-autogen/Latest-version/latest/**.yml`）を読み、コア / 拡張別にコマンドを数える。 |
| `check_coverage.py` | azure-* の網羅照合（Azure Phase 0-11。AWS の check_operations.py / check_assign.py、GCP の check_gcp_coverage.py の Azure 版）。 受入基準「全 REST operation・全 az コマンド・RBAC の欠落 0、割り当ての孤児 0・重複 0」を機械で確かめる。 |
| `check_gen_counts.py` | 機械生成ページの中身の件数を Phase 0 の棚卸し（生成器とは別に作った data/az_commands.tsv）と突き合わせる（見出しの有無だけを 見る check_coverage.py の補い）。az: コマンドごとのパラメーター行数と例の数（コア / 拡張の版ごと）の合計。 |
| `check_links.py` | 生成ページの相対リンクとアンカーの検査（gen_common の gh_anchor とは別実装）。 - フェンスとコードスパンの外の `](target)` を集め、http(s) / mailto 以外は同じスキル内に実在すること（スキルルート外は NG） |
| `check_placeholders.py` | `<placeholder>` が生成ページで消えていないかの検査（AWS で HTML 変換時に `<...>` が落ちた反省。gen_common.esc は使わない）。 |
| `check_skills.py` | azure-* スキルの構造検査（Azure Phase 0-12。AWS の _/tools/aws/tools/check_skills.py と GCP の check_gcp_skills.py を 計画 azure-skills.md「仕様」に合わせた版）。公開前の PR ごとに走らせ、指摘 0・終了コード 0 を完了条件にする。 |
| `clean_page.py` | learn.microsoft.com（en-us）の Markdown 本文（`Accept: text/markdown` で取得）から非本文要素を除き、 reference-researcher が行範囲指定で verbatim 転記できる形にする（Azure Phase 0 part A, item 2）。 |
| `doc_sources.py` | Classify Learn pages by source repo license tier. Usage: python3 -I doc_sources.py META_TXT PUBLIC_REPOS_TSV &gt; doc_sources.tsv |
| `estimate.py` | azure-* スキルの規模・PR 数・期間の見積もり（Azure Phase 0-5 / brief B の 6）。 |
| `estimate2.py` | azure-* の規模・PR 数・期間の見積もり（第 2 版。Azure Phase 0-5、2026-12-02 のユーザー決定を反映）。 |
| `gen_all.sh` | Azure 機械生成の一括実行（layout.md v1.4）。OUT は空か存在しないディレクトリであること（再利用しない）。 使い方: gen_all.sh OUT [REST_FENCE=request-line] [OPS_FENCE=none] |
| `gen_az.py` | Azure CLI（az）の機械生成ページ（layout.md §3.2）。MicrosoftDocs/azure-docs-cli（SHA pin、コア 2.94.0 + 拡張）の リファレンス YAML から `references/cli/<group>/{README.md,<page>.md}` と各スキルの `references/cli/README.md` を書く。 |
| `gen_az_census.py` | az リファレンス YAML（azure-docs-cli）の全キーを階層つきで数える（gen_az.py の取りこぼし検出用）。 Usage: python3 -I gen_az_census.py CLI_YAML_ROOT |
| `gen_azurerm.py` | Terraform AzureRM provider のドキュメントの機械転記（decisions.md 2026-12-02: azure-terraform、MPL-2.0 表示、例は verbatim）。 hashicorp/terraform-provider-azurerm のタグ v5.15.0（commit 78bd7e69）の `website/docs/**` 1,672 ファイルを、1 ファイル 1 ページで |
| `gen_common.py` | Azure 機械生成ページの共通部品（gen_rest.py / gen_az.py / gen_rbac.py / gen_index.py / make_license.py が import する）。 |
| `gen_index.py` | 索引スキル azure-services-index の機械生成（layout.md §3.4）。Phase 0 の表（services.tsv / assign.tsv / retirements.tsv / a_retire_quotes_pages.tsv / old_names.tsv / rbac_ops_by_provider.tsv / rest_providers.tsv / assign_kind.tsv / assign_sdk.tsv）から |
| `gen_rbac.py` | Azure RBAC の機械生成ページ（layout.md §3.3）。MicrosoftDocs/azure-docs（CC BY 4.0、SHA pin）の `articles/role-based-access-control/permissions/<category>.md`（provider operations）と `built-in-roles/<category>.md`（組み込みロール）から、 |
| `gen_rest.py` | Azure REST の機械生成ページ（layout.md §3.1）。azure-rest-api-specs（SHA pin）の OpenAPI から spec unit ごとに `references/rest/<unit-slug>/{README.md,operations-N.md,types-N.md}` と各スキルの `references/rest/README.md` を書く。 |
| `gen_sample.py` | 機械生成ページの試作と実測（Azure Phase 0-5 の見積もり用。本番の生成器ではない）。 |
| `guide_check_unit.py` | 手書きガイド 1 unit の出力を、その unit の入力（整形済み Learn ページ）と機械照合する（brief-guides.md task 4）。 check_skills.py（構造・混入物・ライセンス表示）を補うもので、Codex が繰り返し指摘する「公式の例を verbatim に写していない」 |
| `guide_clean_page.py` | [guide 版] clean_page.py（part A、共有）の写し。手書きガイドの試行（2026-12-02）で見つかった 2 つの欠陥を直した: (1) &lt;br&gt; の直後がリンク（`<br><a ...>`）のセルを戻せず「元から区切られていた」と数えていた → `[` を記法の隙間に許し、 |
| `guide_code_parity.py` | 手書きガイドの入力全体で、Markdown のコードブロックの改行が HTML 版より失われている箇所を数える（試行の指摘 16 の計測）。 a_code_parity.py（part A）の md_blocks / html_blocks を使い、HTML を取得したページ（表のあるページ）だけを対象にする。 |
| `guide_fetch.py` | Azure 手書きガイドの取得・整形（brief-guides.md の task 2、2026-12-02）。 |
| `guide_inventory.py` | Azure 手書きガイドのページ棚卸し（brief-guides.md の task 1、2026-12-02）。 |
| `guide_mirror_check.py` | tier 1 / 3 ページの pin（Learn の git_commit_id）が公開ミラーで開けるかを標本で確かめる（decisions.md: 版の固定・照合は 公開ミラーの原本で行う）。raw.githubusercontent.com/MicrosoftDocs/&lt;mirror&gt;/&lt;git_commit_id&gt;/&lt;source_path&gt; に HEAD を送る。 |
| `guide_page_tiers.py` | ページ単位の tier の表（check_skills.py の --doc-tiers が読む effective_url / tier 形式）を整形の索引から作る。 |
| `guide_ratio.py` | GCP の手書きページと、その出典の Markdown twin（clean_twin.py で整形済み）の大きさの比（brief-guides.md task 3）。 Azure の整形済み入力から出力（転記ページ）の行数・バイトを見積もる係数にする。 |
| `guide_report_tables.py` | unit 一式（out/guides-units-vN）からスキル別の集計表（行数・unit 数・見積もり・印の数）を出す。 |
| `guide_scope_lines.py` | 整形済み入力のうち、issue テンプレートの規則で転記に残る部分の行数・バイト数（in-scope）を数える（PR 単位の見積もりの元）。 |
| `guide_units.py` | 手書きガイドの PR 単位（issue = unit = PR）を作る（brief-guides.md の task 3、2026-12-02）。 |
| `html2text.py` | Strip an HTML file to plain text (stdout). Usage: python3 -I html2text.py FILE |
| `make_assign_b.py` | check_coverage.py / estimate.py 用の割り当て表（kind, id, skill）を作る（Azure Phase 0-4 の part A と part B の結合）。 |
| `make_assign_from_a.py` | part A の現行の割り当て表を check_coverage.py の形式（kind, id, skill）に変換する（Azure Phase 0-11）。 |
| `make_license.py` | 各 azure-* スキルの LICENSE.md と、機械生成部分の SKILL.md（部分版の土台）を書く（layout.md §6・§7、decisions.md）。 |
| `mark_held_units.py` | PR 単位の案（plan_units.py の出力）に「秘密情報らしい値の利用者確認待ち」の印を付ける（decisions.md 2026-12-02「gen3 の結果を受けて」）。 data/secret_held.tsv の値（sha256 のみ。利用者が out/gen3-secret-review.tsv で確認中の azurerm の例の 72 種）を含むページが |
| `plan_units.py` | Azure 機械生成ページ（out/gen1）を PR 単位に分ける案（2026-12-02、brief-gen.md Task 8。AWS の plan_units.py を複製して Azure 用に変えたもの: 出力名を &lt;skill&gt;-m&lt;n&gt;.txt（m = machine。手書きガイドの unit は別エージェントが &lt;skill&gt;-&lt;n&gt; で作り、 |
| `rbac_inventory.py` | Azure RBAC の組み込みロールと resource provider operations の棚卸し（Azure Phase 0 / 0-11 の RBAC 照合の正）。 |
| `rest_inventory.py` | azure-rest-api-specs の operation 棚卸し（Azure Phase 0-5 / 0-11 の REST 照合の入力を作る）。 |
| `rest_measure.py` | REST の機械生成ページの規模を spec から見積もる（Azure Phase 0-5 / estimate.py の入力）。 |
| `run_checks.sh` | 生成物の検査を全部回す（markdownlint は npx のため sandbox 外で実行すること）。結果は OUT-checks/ に保存。 使い方: run_checks.sh OUT |
| `sdk_inventory.py` | Azure SDK（JS / Python / Rust）のパッケージ棚卸し（Azure Phase 0-8）。azure-sdk-* スキルの分割と pin の根拠を作る。 |
| `secret_feed.py` | 生成ページを secret_gate.py の STDIN 形式（`+++ b/<path>` と `+<line>`）にして標準出力へ流す。値は加工しない。 Usage: python3 -I secret_feed.py GEN_ROOT [GLOB=azure-*] \| python3 -I secret_gate.py |
| `secret_gate.py` | Secret-pattern gate, Azure edition (2026-12-02; copied from _/tools/aws/tools/secret_gate.py and extended). |
| `secret_review.py` | secret_gate.py の許可リスト（data/secret_allow.tsv）のうち人の確認が要る値を、値を出さずに一覧にする（2026-12-02）。 各ヒットについて、生成ページの行・鍵名・形（英大文字→A、小文字→a、数字→9、16 字まで）・長さ・そのページ自身の出典ファイルで |
| `secret_shapes.py` | secret_gate.py の要確認ヒットを「値を出さずに」分類する補助。値は形だけ（英大文字→A、小文字→a、数字→9、記号はそのまま、 16 字で打ち切り）と長さ、鍵名、ページの種類で集計し、値の sha256 と出典の照合結果を data/secret_allow.tsv の候補として書く。 |
| `selftest_checks.py` | check_skills.py / check_coverage.py の自己テスト（Azure Phase 0-11 / 0-12）。合成スキルを OUT_DIR に作り、 正常系（終了コード 0）と注入した不良（終了コード 1、注入した種類ごとに検出されること）を確かめる。 |
| `selftest_gen_checks.py` | check_links.py / check_placeholders.py / check_gen_counts.py の自己テスト（注入した壊れを検出するか）。 GEN_ROOT の 1 スキル（azure-storage-account）を SCRATCH に複製して壊し、各検査の終了コードを確かめる。ファイルは消さない。 |
| `simulate_units.py` | Azure 版（2026-12-02、AWS の simulate_units.py を複製。unit 名 &lt;skill&gt;-m&lt;n&gt;.txt、対象 azure-*）。 PR 単位の案（plan_units.py の出力）を、main の現状 + 開いている試行 PR + 各 PR を順に足したときに、各時点でページ内の |
| `split_sections.py` | 長いページ（REST の Storage Accounts - Create 412KB、az storage account 149KB 等）を見出し単位の行範囲索引にする （Azure Phase 0 part A, item 3）。 |
| `unit_tree.py` | Assemble / check ONE machine-generated azure-* unit (out/units-v7/&lt;skill&gt;-m&lt;n&gt;.txt) inside a worktree (2026-12-02, issue template $Z/out/units-v7/ISSUE_TEMPLATE.md). Azure edition of $A/tools/unit_tree.py. |

## 5. unit 数と PR の大きさ

### 5.1 件数

| 種類 | unit 数 | 見積もり行数 | 置き場所 |
| --- | --- | --- | --- |
| 手書きガイド | **942**（33 スキル、16,322 ページ） | 3,135,131 | `$Z/out/guides-units-v8/<skill>-<n>.tsv` |
| 機械生成 | **503**（38 スキル） | 1,787,715 | `$Z/out/units-v7/<skill>-m<n>.txt` |
| 合計 | **1,445** | 4,922,846 | |

- 計画書の保留節・#2280 の本文・依頼の文面にある「946 unit」「505 unit」はディレクトリのファイル数で、unit 数ではない。946 は 942 unit の TSV に `_page_tiers.tsv`・`_skipped.tsv`・`_summary.tsv`・`_units.tsv` の 4 つを足した数、505 は 503 unit に `FILING.tsv` と `ISSUE_TEMPLATE.md` を足した数。正しい unit 数は 942 と 503（`_summary.tsv` の合計、`FILING.tsv` の 503 行、機械生成 issue テンプレートの記載「503 units」で一致）。
- Terraform azurerm の保留は **36 unit = `held_for_secret_review` 35 + `blocked_by_held` 1**（`azure-terraform-m32`）。`units-v7.held.txt` が 36 行なのは見出しのコメント行を含むため。`azure-terraform` の機械生成 54 unit のうち、起票できる状態（`status=file`）は 18。
- 手書きガイドが 0 の 8 スキル: `azure-ai-search-services` / `azure-cosmos-db-nosql` / `azure-databricks` / `azure-foundry-agents` / `azure-foundry-models` / `azure-machine-learning` / `azure-redis` / `azure-services-index`（tier 2 と索引）。機械生成が 0 の 3 スキル: `azure-sdk-js` / `azure-sdk-python` / `azure-sdk-rust`（LICENSE.md は `_license-only`）。

スキル別（ガイドは `_summary.tsv`、機械生成は `FILING.tsv`）:

| スキル | ガイドのページ | ガイド unit | ガイドの見積もり行 | 機械生成 unit | 機械生成の行 | うち保留 | unit 合計 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `azure-ai-search-services` | 0 | 0 | 0 | 16 | 59,671 | 0 | 16 |
| `azure-aks` | 40 | 3 | 9,198 | 15 | 55,885 | 0 | 18 |
| `azure-analytics` | 1,756 | 87 | 308,130 | 20 | 73,551 | 0 | 107 |
| `azure-apim-integration` | 584 | 35 | 116,435 | 14 | 50,206 | 0 | 49 |
| `azure-app-dev-services` | 466 | 27 | 94,127 | 7 | 24,469 | 0 | 34 |
| `azure-app-service-swa` | 331 | 22 | 75,921 | 12 | 45,349 | 0 | 34 |
| `azure-architecture` | 191 | 11 | 22,562 | 1 | 1,426 | 0 | 12 |
| `azure-backup-recovery` | 709 | 39 | 131,886 | 14 | 55,222 | 0 | 53 |
| `azure-bicep-arm` | 562 | 36 | 122,382 | 12 | 44,599 | 0 | 48 |
| `azure-cli-azd` | 168 | 10 | 31,484 | 2 | 7,260 | 0 | 12 |
| `azure-communication-services` | 550 | 40 | 134,833 | 4 | 14,551 | 0 | 44 |
| `azure-container-apps-acr` | 326 | 21 | 73,542 | 14 | 52,507 | 0 | 35 |
| `azure-cosmos-db-nosql` | 0 | 0 | 0 | 9 | 32,320 | 0 | 9 |
| `azure-databricks` | 0 | 0 | 0 | 1 | 2,702 | 0 | 1 |
| `azure-developer-tools` | 211 | 10 | 27,900 | 4 | 16,609 | 0 | 14 |
| `azure-enterprise-workloads` | 292 | 23 | 71,529 | 7 | 27,423 | 0 | 30 |
| `azure-foundry-agents` | 0 | 0 | 0 | 2 | 5,577 | 0 | 2 |
| `azure-foundry-models` | 0 | 0 | 0 | 8 | 28,196 | 0 | 8 |
| `azure-functions-host` | 375 | 35 | 122,307 | 4 | 12,534 | 0 | 39 |
| `azure-governance-cost` | 515 | 33 | 96,053 | 23 | 85,766 | 0 | 56 |
| `azure-health-data-services` | 119 | 6 | 17,894 | 3 | 8,242 | 0 | 9 |
| `azure-key-vault-security` | 202 | 9 | 25,845 | 14 | 50,923 | 0 | 23 |
| `azure-machine-learning` | 0 | 0 | 0 | 11 | 40,116 | 0 | 11 |
| `azure-migrate-transfer` | 355 | 22 | 65,399 | 16 | 58,434 | 0 | 38 |
| `azure-monitor-insights` | 1,962 | 95 | 303,555 | 18 | 69,427 | 0 | 113 |
| `azure-native-isv` | 64 | 3 | 7,575 | 12 | 46,815 | 0 | 15 |
| `azure-networking` | 1,681 | 91 | 321,446 | 37 | 144,043 | 0 | 128 |
| `azure-rbac-identity` | 388 | 23 | 79,508 | 9 | 32,702 | 0 | 32 |
| `azure-redis` | 0 | 0 | 0 | 1 | 4,148 | 0 | 1 |
| `azure-sdk-js` | 34 | 3 | 8,760 | 0 | 0 | 0 | 3 |
| `azure-sdk-python` | 70 | 5 | 16,012 | 0 | 0 | 0 | 5 |
| `azure-sdk-rust` | 14 | 1 | 2,586 | 0 | 0 | 0 | 1 |
| `azure-service-bus-events` | 712 | 36 | 129,747 | 12 | 44,634 | 0 | 48 |
| `azure-service-fabric` | 425 | 27 | 87,637 | 8 | 23,152 | 0 | 35 |
| `azure-services-index` | 0 | 0 | 0 | 47 | 77,985 | 0 | 47 |
| `azure-specialized-services` | 221 | 13 | 47,410 | 8 | 27,314 | 0 | 21 |
| `azure-sql-relational` | 600 | 43 | 134,386 | 22 | 83,037 | 0 | 65 |
| `azure-storage-account` | 702 | 42 | 136,147 | 13 | 48,097 | 0 | 55 |
| `azure-storage-solutions` | 317 | 15 | 47,318 | 7 | 27,278 | 0 | 22 |
| `azure-terraform` | 54 | 4 | 11,602 | 54 | 225,994 | 36 | 58 |
| `azure-virtual-machines` | 1,326 | 72 | 254,015 | 22 | 79,551 | 0 | 94 |
| 合計 | 16,322 | 942 | 3,135,131 | 503 | 1,787,715 | 36 | 1,445 |

### 5.2 PR の上限

- 1 PR = 1 issue = 1 unit。上限は pages + README + LICENSE.md で 4,350 行 / 328,000 バイト、部分版 SKILL.md を含む PR 全体で 4,500 行 / 340,000 バイト（`git diff --numstat` の合計と diff のバイト数）。
- **推奨は 300 KB 未満**。AI レビューの local-llm は diff が 300,000 バイトを超えると実行されない（AWS で確認）。超える PR は、他の検査がすべて通れば local-llm なしでマージしてよい（2026-12-09 のユーザー決定、AWS の常設の許可）。
- 現状の計画は推奨を超えるものを含む:
  - 機械生成 503 unit のうち 37 unit がファイルのバイト数で 300,000 を超える（最大 327,301）。
  - diff のバイト数はファイルのバイト数より大きくなる（機械生成テンプレートの検証で、計画 270,676 B の unit が diff 284,387 B）。
  - 手書きガイドは見積もりで 295,200 B に詰めてあるが、見積もりの誤差で実際の diff が 300,000 を超えうる。
- 300 KB 未満に収めるなら、`plan_units.py` / `guide_units.py` の上限を下げて unit を作り直す（unit 数は増える）。どちらにするかは未決（10 章）。

### 5.3 保留 unit（Terraform azurerm）の扱い

- 2026-12-02: azurerm の例にある秘密情報らしい値 72 種（228 か所）を、ユーザー自身が確認することになった（ユーザー決定）。値は伏せた形のみの一覧で確認し、本書には値も形も載せない。確認が済むまで該当ページを含む unit は起票しない、とした。
- **2026-12-11: ユーザーが確認済みと回答。** 再開時に 36 unit を起票の対象に戻す。
- 起票に戻すには仕組みの更新が要る。現状は次のとおりで、このままでは 36 unit を組み立てられない:
  - `FILING.tsv` の status が `held_for_secret_review (do not file)` / `blocked_by_held (do not file)` のまま。
  - `unit_tree.py` は `out/units-v7.held.txt` と `out/units-v7.held.blocked.txt` に載る unit を exit 3 で拒否する。
  - `unit_tree.py check` は diff を `secret_gate.py` に通し、許可リスト（`data/secret_allow.tsv`、確認済み 18 件）に無い値を要確認（rc 1）にする。保留中の 72 種は `data/secret_held.tsv` にあり、許可リストには入っていない。
- 手順の案: 確認済みの 72 種を許可リストへ移す → `mark_held_units.py` を再実行して held 一覧を空にする → `FILING.tsv` の status を作り直す → `secret_feed.py | secret_gate.py` で全生成物が rc 0 になることを確かめる。`FILING.tsv` を作ったスクリプトが `tools/` に無いため、最後の手順の具体的な方法は未確認。

## 6. ユーザー決定とコーディネーター決定（日付順）

出典は `$Z/decisions.md`、計画書の保留節、作業記録。意味を変えずに要約した。

### 2026-12-01

- ユーザー指示「aws, azure は少し開始を待ってください」で AWS・Azure を保留（翌日に解除）。

### 2026-12-02

- **保留解除（ユーザー）**: AWS と Azure を並列で進め、issue にできない部分（Phase 0・生成器・全件生成・PR 単位の確定）を先に済ませてから、各々 `/create-issue-tree` で起票し `/implement-issue-tree` で消化する。件数の多さは許容。
- **ライセンスの tier（ユーザー）**: tier 2（公開リポジトリ・明示ライセンスの無い原本）は機械生成だけで作る（MIT の REST spec・az CLI・SDK と CC BY 4.0 の組み込みロール一覧から作る機械生成ページのみ。ガイド本文は転記せず、URL と見出しのみ）。tier 3 は厳しい方に合わせて転記する（entra-docs は CC BY 4.0 と MIT の両方を表示、azurerm docs は MPL-2.0 の表示を付けて転記）。
- **転記の取得元（コーディネーター）**: Learn の en-us Markdown（`Accept: text/markdown`、`[!INCLUDE]` 展開済み）とし、版の固定・照合は公開ミラーの原本（`git_commit_id`）で行う。表・見出しを含むページだけ HTML も取得して `<br>` の連結と H1 を復元し、戻せない箇所は目視確認の対象として列挙する。Go のコードは転記しない。版が混ざるページは `?view=` を必ず指定する。Anomaly Detector / Metrics Advisor / Content Moderator / LUIS の退役状況は収録前に公式で確認する。
- **Phase 0 ゲート（ユーザー）**: 規模は b 案・ガイド全ページ（当時の見積もり約 356 万行・861 PR）。Learn のガイドは転記可能な全ページ、az は拡張を含む全コマンド、REST は operation と型の表まで（`x-ms-examples` の JSON 例は入れない）。新設提案 14 スキルはすべて採用（41 スキル）。退役告知のあるサービス 13 件は索引のみ。組み込みロールは各スキルに載せる（GCP の iam ページと同型）。
- **同（コーディネーター）**: ARM テンプレートリファレンスは対象外（REST 表・Bicep の担当範囲で代替、索引に URL）。azurerm docs は MPL-2.0 表示付きで全件転記。巨大 az グループと `confirm` 付き 26 行は Phase 1 で公式と照合して確定する（未実施）。
- **ガイド棚卸し・機械生成の結果を受けて（ユーザー）**: **規模は約 1,370 PR で承認**（ガイド 963 + 機械生成 406 前後）。コード例の無いガイドページは `gcp-architecture` と同じ例外（公式にコードがある場合だけ載せ、借用・捏造しない）。機械生成ページは AWS と同じ例外（REST は仕様から組んだ要求行 = メソッド・パス・api-version、値・本文なし、`Generated example (not in the official docs): ...` 行付き。RBAC・索引は公式例が無ければ fence を省く。無関係な借用はやめる）。この 2 つの例外は規約 PR で足す（#1484 の先例）→ PR #1506 でマージ済み。C# / Java のコードは外す（Go も外す。CLI・PowerShell・Bicep・JSON・YAML・KQL 等は残す）。
- **同（コーディネーター）**: 自動生成に近い一覧ページ（security-controls-policy、release notes、version history）は転記しない。KQL リファレンス（`/kusto`）は `azure-monitor-insights`。`/stream-analytics-query` は `azure-analytics`。`/sql` は Azure SQL として割り当て済みのページのみ（SQL Server 一般の T-SQL リファレンスは対象外）。`/azure/developer` は各言語の `azure-sdk-*` か `azure-developer-tools`。担当の無いロールは `azure-rbac-identity`。**az help の破壊的な例（`--yes`、`az group delete`、公開 blob 等）は verbatim のまま、Notes に注意の 1 行を自動で出す。**
- **gen3 の結果を受けて（ユーザー）**: tier 2 の docs 索引（45 サービス・161 ページ、URL と見出しのみ）は `azure-services-index` へ移す（#1506 の例外範囲に収まるため規約 PR は不要）。**azurerm の例の秘密情報らしい値 72 種（228 か所）はユーザー自身が確認する。確認が済むまで該当ページを含む PR は起票しない。**
- **同（コーディネーター）**: コードの無い azurerm の 1 ページは通常規則（担当範囲内の関連ページから `Snippet taken from` で借りる、無ければ統合）で扱う。
- **guides-units-v7 の未決点（コーディネーター）**: `/policy-reference` の 33 ページ・`guest-configuration-baseline*`・`azure-sdk-library-package-index` も一覧ページとして除外（`tables-features` は残す）→ unit v8。1 つのフェンスだけでページの目安を超える 5 ページはフェンスを分割・省略せず 1 ページのまま載せる。Agent Grid の 2 ページは `azure-networking`。`/stream-analytics-query` は原本が tier 2 のため転記しない。`/sql` の追加 0・除外 99、`/azure/developer` の Java / Go 26 ページ除外は確定。
- **PR の大きさ（コーディネーター、見積もり第 2 版）**: 4,500 行 / 340KB から部分版 SKILL.md の予約 150 行 / 12,000 B を引いた 4,350 行 / 328,000 B で数える。計画書の当初の「約 3〜4k 行、上限 5k 行」はこれで置き換えた。

### 2026-12-09（AWS での決定、Azure にも適用）

- diff が local-llm の 300KB を超える PR は、他の検査がすべて通れば local-llm なしでマージしてよい（ユーザー決定、常設）。

### 2026-12-11

- **Azure は保留（ユーザー）。** 再開の指示があるまで起票しない。追跡 issue #2280。
- **再開時は AWS の訂正の規則を Azure にも適用する（ユーザー）。** `brief-guides.md`・`brief-gen.md`・issue テンプレートに足してから起票する（7 章）。
- **az help の破壊的な例に生成器が付ける注意の 1 行（2026-12-02 の決定）は残す（ユーザー）。** 試行のレビューで指摘が出たら見直す。
- **azurerm の秘密情報らしい値の確認はユーザーが済ませた（ユーザー）。** 保留の 36 unit は起票してよい（5.3 節の仕組みの更新が先）。
- 推奨の再開手順は、10 件前後の小さな試行ツリー（ガイド・REST・az・RBAC・索引）から（8 章）。

PR 数の推移（参考）: Phase 0 ゲートの承認は 861 PR（b 案、2026-12-02）→ ガイド棚卸し後の承認は約 1,370 PR（同日）→ 現在の unit 計画は 1,445（unit v8 と units-v7）。1,445 は承認時の約 1,370 より多いが、再承認の記録は無い（10 章）。

## 7. 訂正の規則（AWS と同じ）

2026-12-11 のユーザー決定で、`aws-*` の手書きガイドの訂正規則を Azure にもそのまま適用する。原文は CLAUDE.md の `aws-*` の項（「手書きガイドの訂正規則」）。Azure 版の依頼書と issue テンプレートには、まだ入っていない。

| 規則 | 書き方 |
| --- | --- |
| 本文の訂正は明示の根拠があるときだけ | 根拠は同じページ・その機能を担当する公式ガイド・料金ページ・API リファレンス（Azure では REST spec / az リファレンスが相当すると考えられるが、適用範囲は再開時に確認）が明記する事実に限る。推論だけの訂正はしない。`## Notes` に `- Corrected from the official docs: the source says "..."; <URL> (retrieved <date>) shows ...` を正確にこの書式で残す。直すのは値と文だけで、原文に無い手順・コマンドの書き足しはしない |
| 壊れた例・危険な例 | 動かない・危険な公式例（それ自体が破壊的な例を含む）と、直すには原文に無い手順の書き足しが要るものは、ブロック単位（例・段落・箇条書きの項目・節）で省く。`## Notes` の `- Omitted: ...` に省いたものと理由だけを書く（代わりの手順・散文は足さない）。1 文だけ省くと残りが原文の連続した一部でなくなる場合も、ブロックごと省く |
| Adapted はコードだけ | `Adapted (not in the official docs): ...` はフェンスの外・直前に 1 行置き、`## Notes` に根拠を書く。散文には使わない |
| 編集者の Caution を書かない | 編集者の `- Caution:` 行は新たに書かない（AWS では既存の警告型を legacy として残し、プレースホルダー注記・「原文どおり」型は削除した）。例外は 2026-12-11 に残すと決めた生成器の az の注意の 1 行（4.1 節） |
| 非推奨 | `- Deprecated: <URL> (retrieved <date>) states "..."` と公式の文を verbatim で引用する。言い換えない |
| 借用 | 借りるのは担当範囲内の関連するページの fence だけで、`Snippet taken from <URL>` と明記して verbatim に写す。無関係な借用はしない |

Azure 固有の注意:

- 手書きガイドは fence の例外（4.1 節）があるため、コードの無いページは借用せず `- No official example:` 行で済む。現行のガイド用テンプレート（規則 6）は「`Snippet taken from` は拒否」と書き、`guide_check_unit.py` もそう検査する。`Omitted:` でページの fence がすべて無くなった場合に `- No official example:` 行で済ませるか、関連ページから借りるかは未決（10 章）。
- 現行のガイド用テンプレートの規則 10 は、破壊的なコマンドや広い権限を「使い捨てのサブスクリプションを前提とする旨の Notes 行」付きで残すよう求めている。これは編集者の注意書きに当たり、上の規則と食い違う。再開時に `Omitted:` 方式へ書き換える。
- 機械生成ページの指摘は PR で直さず、生成器を直して再生成する（機械生成テンプレートの規則）。

AWS で確定した運用の補足（作業記録から）:

- 必須チェック `ai-review / ai-review-gate` は codex と antigravity のレビュージョブに P0 / P1 が無いときだけ通る。スレッドを解決しても通らないため、同じ P0 / P1 が再度出たら「Caution で返して解決」はできず、ブロック単位の `Omitted:` にする。
- local-llm の P0 / P1 も gate を落とすため、codex / antigravity と同じく `Corrected` / `Omitted:` で直す。
- ランの自動修正は推論で原文を書き換えたり編集者の文を足したりする（ランは `guide_check_unit.py` を実行しない）。マージ前に必ず `guide_check_unit.py` を通し、根拠の無い訂正は原文に戻すかブロックごと `Omitted:` にする。
- 型が決まったら、そのラウンドの前に PR 全体を grep して同じパターンを揃える。

## 8. 再開の手順

### 8.1 準備（起票の前）

1. ローカル成果物が残っているか確かめる（11 章の一覧）。失われていれば、リポジトリの `tools/azure/` を `_/tools/azure/` へ写してツールと決定表を戻し、本書の 3・4 章に従って取得・生成をやり直す（取得日が新しくなるので pin も更新する）。
2. 残っていても、取得日（2026-12-02）からの差分を確かめる: REST spec の `main`、az CLI の版、azurerm のタグ、Learn の本文（`git_commit_id` の変化）。進んでいれば再生成・再取得するか、2026-12-02 の pin のまま進めるかを決める。
3. `$S` の clone（4.2 節の表）を取り直す。手書きガイドの再整形をするなら生の Markdown も再取得する。
4. 依頼書 `brief-guides.md`・`brief-gen.md` と、2 つの issue テンプレート（`out/guides-units-v8/ISSUE_TEMPLATE.md`、`out/units-v7/ISSUE_TEMPLATE.md`）に 7 章の訂正の規則を足す。ガイド用テンプレートの規則 10（編集者の注意書き）を書き換える。
5. 保留 36 unit を起票の対象に戻す（5.3 節）。
6. スクリプト・テンプレート・unit TSV・`units-v7.plan.tsv` に埋め込まれた `$Z` / `$S` の絶対パスが、作業する環境で正しいか確かめる（worktree には `_/` が複製されないため、issue 本文では main ツリー側の絶対パスを渡す。AWS で実証済み）。
7. PR の大きさを 300 KB 未満に収めるかを決め、必要なら unit を作り直す（5.2 節）。
8. ruleset の必須チェックの現状を確かめる（AWS 波 1 の途中で何度か変わった。現在の必須コンテキストは未確認）。

### 8.2 試行ツリー（約 10 unit）

1. 種類を散らして 10 件前後を選ぶ: 手書きガイド（通常のページ、`part=k/n`、tier 3、`no-code`、C# / Java 除外のあるページ、スキルの最初の unit）、REST、az（破壊的な例の注意行を含むページ）、RBAC、索引（`azure-services-index`）。各スキルの unit は直列（ガイド → 機械生成 m1 → m2 …）なので、機械生成の unit を選ぶときは依存（`FILING.tsv` の `depends_on`）の前提も含める。依存の無い機械生成 unit（ガイド 0 のスキルの m1。例 `azure-ai-search-services-m1`）は単独で流せる。
2. `/create-issue-tree` で起票する（ルートに試行用のトラッキング issue、子に unit の issue。本文は各 issue テンプレートを埋める）。
3. `/implement-issue-tree` で流す（引数は 8.4 節）。
4. 各 PR をマージ前に手元で検証する（8.5 節）。
5. レビュー結果で規則・テンプレート・生成器を直す（機械生成の指摘は生成器を直して新しい gen を作る）。

### 8.3 全件の起票

- 残りを `/create-issue-tree` で起票する。GitHub の sub-issue は 1 親 100 件まで（101 件目は HTTP 422。紐付かない孤児が残る）。約 1,445 件なので Phase 親は 15 個以上にし、各 Phase を 100 件以下にする。
- スキル内の unit は直列（ガイドの unit → 機械生成の m1..mN、`depends_on` は `FILING.tsv`）、別スキルは並列にできる。保留を外す前の `FILING.tsv` では 8 スキルがガイドを持たず m1 から始まる。
- 機械生成の unit はスキルの全ガイド unit のページがブランチに無いと `unit_tree.py build` が exit 2 で拒否する。

### 8.4 `/implement-issue-tree` の引数（AWS 波 1 と同じ）

```json
{
  "parallel": 3,
  "autoMerge": true,
  "externalChecks": [{ "app": "github-actions", "context": "ai-review / ai-review-gate" }],
  "skipLabels": ["hold:manual"]
}
```

- `externalChecks` は 2026-12-06 の PR #1947 以降の必須チェック。それ以前の `codex / review` で起動したランは merge-exec で止まった。Cursor Bugbot は 2026-12-07 に外した。
- 既定の `maxResidualWorktreeBytes`（50 GiB）では、1 件あたりの予約（約 85 GB）が上限を超え、実装段階は 1 件ずつになる（PR 作成後の監視は重なる）。並列にするには「現在の残置量 + parallel × 約 85 GB」以上にする。引数を変えるのはユーザーの了承を得てから。
- 1 ランの着手は約 27 件・マージは約 20 件（agent 予算 1000）。同じ設定で再実行して進める。1 ランで worktree が数十個残る（上限 100）。削除はユーザーの許可を得て、clean かつマージ済みのものだけ。
- ランの途中で skills を更新する PR を main に入れるとハッシュ不一致でランが止まる。止まったら同じ引数で起動し直す。

### 8.5 マージ前の手動検証

AWS 波 1 では `autoMerge: true` でも、ほとんどの PR がランの外で手動マージになった（G0 ゲートで止まる、local-llm が必須でない、自動修正が原文を書き換える等）。各 PR で次を確かめてからマージする。

1. PR のブランチを専用の clone（main の作業ツリーではない）に取り、`guide_check_unit.py --strict-prose --check-skills`（手書き）または `unit_tree.py check`（機械生成）を新規に実行して findings 0 を確認する。
2. `npx -y markdownlint-cli2 "skills/<skill>/**/*.md"` が 0。
3. diff を `secret_gate.py` に stdin で渡して rc 0（空でない入力を確認）。
4. `gh pr checks` に pending が無く、`ai-review / ai-review-gate` を含む必須チェックが pass。
5. 未解決のレビュースレッドが 0（main の ruleset は全解決が必須）。修正が push 済みであることを `git diff` で確かめてから、GraphQL の `resolveReviewThread` で解決する。誤検出は根拠を PR コメントに書いてから解決する。

### 8.6 止まった PR の扱い（AWS 波 1 の教訓）

- 止まった PR（fix 予算切れ、G0 ゲートで停止、`guide_check_unit.py` の findings が 0 でない、同じ行の修正の繰り返し）の issue に `hold:manual` を付け、修正担当のエージェントを専用の clone（`gh repo clone ... -- --depth 1`、絶対パスを渡す）で起動する。ランは `skipLabels` で待たせる。
- 修正担当にも 7 章の規則を渡す。自動修正が足した編集者の文は消し、推論の訂正は原文に戻すかブロックごと `Omitted:` にする。
- 5 ラウンドで収束しなければ止めてユーザーに報告する。延長はユーザーの承認を得て 1 ラウンドずつ。
- 下流の issue がすべて止まった PR を待っているときは再実行しても何も始まらない。止まった PR をマージして `hold:manual` を外してから、同じ引数で再実行する。
- マージ後に、そのランの worktree のうち clean でマージ済みのものを、ユーザーの許可を得て `git worktree remove` する。
- 一時的なネットワーク・`gh` 認証・GitHub GraphQL の失敗はバックオフして再試行する。

## 9. 費用の見積もり（AWS 波 1 の実績から）

- AWS 波 1（issue ツリー #1511、241 件）は、約 9 日・48 ラン（`/implement-issue-tree` の実行）かかり、週の利用上限に 1 回達した。手書きガイドの PR は、ほぼ全件に修正担当のエージェントが要った。
- Azure は約 1,445 件で、AWS 波 1 の約 6 倍。同じ比率なら単純計算で約 54 日・約 290 ラン・週の上限に数回、という規模になる（比例の推算で、実測ではない）。
- Phase 0 の見積もり第 2 版の期間（全ページ案で 11.3〜46.6 日、1 PR あたり 2〜5 ラウンド）は、AWS 波 1 の実績より前の仮定で、楽観的と考えられる。
- 手書きガイド 942 unit は AWS と同じく修正担当がほぼ全件に要る前提で見積もるのが安全。機械生成 503 unit は検査が生成器側で済むため手間は少ないと見込むが、Azure の機械生成ページが AI レビューを通った実績はまだ無い（試行で確かめる）。

## 10. 未確認・未決の事項

| 事項 | 状態 |
| --- | --- |
| 規模の再承認 | 承認は約 1,370 PR（2026-12-02）。現在の計画は 1,445 unit。再承認の記録は無い |
| PR を 300 KB 未満にするか | 機械生成の 37 unit がファイルだけで 300,000 B 超。unit を作り直すか、local-llm なしのマージで進めるか未決 |
| ツールのリポジトリへの保管 | 2026-12-11 に、ツールと小さな決定表を `tools/azure/` に保管する別の PR を作る方針。取得データと生成物・unit は保管しない |
| `FILING.tsv` の生成方法 | 作ったスクリプトが `tools/` に見当たらない（未確認） |
| `$S` の clone の取り方 | `specs` 以外の clone 方法（sparse の設定等）と `cliext/sha.txt` の作り方は未確認 |
| 保留 36 unit の解除手順 | 5.3 節の案。確認済み値の許可リストへの移し方と `FILING.tsv` の再生成は未実施 |
| `confirm` 付きの割り当て 26 サービス行 | 個別の確認は未実施（Connectors を `azure-apim-integration` に入れるか、Operator Service Manager・Windows ESU・Connected Cache を OUT にするか等） |
| Anomaly Detector / Metrics Advisor / Content Moderator / LUIS の退役状況 | 未確認（`confirm` 付きで `azure-ai-search-services` 側に置いた） |
| Health Bot の tier | 未確認（tier 2 として見積もった） |
| `Omitted:` で fence が無くなったガイドページの扱い | `- No official example:` 行で済ませるか、関連ページから借りるか未決（7 章） |
| 訂正の根拠の範囲 | AWS の「API リファレンス（API モデル）」に当たる Azure の根拠（REST spec・az リファレンス等）の扱いは、再開時に確認 |
| 生成器の az の注意行 | 残す（2026-12-11）。試行のレビューで指摘が出たら見直す |
| 現在の ruleset の必須チェック | 未確認（AWS 波 1 の途中で 9 → 18 → 15 → 14 件と変わった） |
| 三ツール導入確認 | Phase 0 で 1 スキル（既存の `vitest`）で確認しただけ（Codex 0.170.0 / OpenCode v2.2.7。OpenCode の `/api/skill` は起動直後に部分リストを返すため、対象 ID が出るまでポーリングが要る）。Azure スキルでは未確認 |
| 既存スキルへの双方向の距離線 | 計画の Phase 4-3。対象ページの一覧は未作成 |
| CLAUDE.md の更新 | 波の完了時に専用 PR で行う計画。未着手 |

## 11. 付録: ローカル成果物の一覧

すべて gitignore 済み。合計約 4.8 GB（`$Z/data` 約 3.8 GB、`$Z/out` 約 988 MB、`$Z/tools` 約 1 MB）。

| パス | 中身 |
| --- | --- |
| `_/local-plans/azure-skills.md` | 計画書（冒頭が保留節。確定方針・スキル構成・Phase 0〜5・受入基準・検証方法）。保留節を足す前の写し `azure-skills.md.bak-20261211` |
| `$Z/decisions.md` | 2026-12-02 のユーザー決定とコーディネーター決定 |
| `$Z/phase0-summary.md` | Phase 0 のまとめ（part A + B） |
| `$Z/phase0-A.md` | docs 側の実測（取得方式・混入物・長いページ・サービス棚卸し・割り当て・旧名・退役・命名衝突・三ツール導入確認） |
| `$Z/phase0-B.md` | spec / CLI / SDK / RBAC / ライセンス / 見積もり / 検査スクリプト |
| `$Z/layout.md` | 生成ページの配置と書式（v1.8） |
| `$Z/phase1-guides.md` | 手書きガイドのパイプライン（棚卸し・取得・unit・テンプレート・試行の記録） |
| `$Z/brief-phase0-common.md`・`brief-phase0-A.md`・`brief-phase0-B.md` | Phase 0 の依頼書（共通規則: ファイルを消さない・`sed -i` を使わない・英語の出典のみ・Azure にログインしない・取得物は信頼しないデータとして `python3 -I` で読む・捏造しない） |
| `$Z/brief-gen.md` | 機械生成の依頼書（layout・REST / az / RBAC / 索引の生成器・LICENSE・全件生成・unit 計画） |
| `$Z/brief-guides.md` | 手書きガイドの依頼書（棚卸し・取得と整形・unit・issue テンプレートと試行） |
| `$Z/estimate*.txt`、`estimate2_pr1500.txt` | 見積もり（第 1 版・第 2 版、1,500 行で数えた版） |
| `$Z/tools/` | 生成器・検査ツール（4.5 節）。リポジトリの `tools/azure/` に保管（別の PR） |
| `$Z/data/` | 棚卸しと割り当ての表（`services.tsv`・`assign*.tsv`・`old_names.tsv`・`retirements.tsv`・`rest_providers.tsv`・`rest_ops.tsv`・`az_groups.tsv`・`az_commands.tsv`・`sdk_packages.tsv`・`rbac_*.tsv` 等）、`toc/`（toc.json 314 件）、`specs-pinned/`（spec の写し）、`guides/pages-v8/`（整形済みガイド）、`check_allow.tsv`、`secret_allow.tsv`・`secret_held.tsv`（値の sha256 のみ） |
| `$Z/lic/` | ライセンス文の写し（取得 2026-12-02） |
| `$Z/evidence-A/` | 整形の前後の実物、節索引、導入確認のログ |
| `$Z/out/gen7/` | 機械生成の最終（38 スキル + `_license-only/` の 3 スキル、`PINS.md`）。検査結果 `gen7-checks/`、ログ `gen7.gen_all.txt` / `gen7.run_checks.txt`。旧版 `gen1`〜`gen6` は置き換え済み |
| `$Z/out/units-v7/` | 機械生成の unit 503 件、`FILING.tsv`、`ISSUE_TEMPLATE.md`（テンプレート m2）。計画 `units-v7.plan.tsv`、保留 `units-v7.held.txt` / `units-v7.held.blocked.txt`、`units-v7.simulate.txt`、`units-v7.status.txt`（`ALLDONE`）。旧版 `units-v1`〜`v6` |
| `$Z/out/guides-units-v8/` | 手書きガイドの unit 942 件、`_units.tsv`・`_summary.tsv`・`_skipped.tsv`・`_page_tiers.tsv`、`ISSUE_TEMPLATE.md`（テンプレート v3）。旧版 `guides-units-v1`〜`v7` |
| `$Z/out/gen3-secret-review.tsv` | azurerm の秘密情報らしい値の確認用の一覧（伏せた形）。2026-12-11 に確認済み。本書には内容を載せない |
