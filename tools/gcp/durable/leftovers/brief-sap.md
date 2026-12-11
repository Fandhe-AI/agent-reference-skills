# 担当 sap: gcp-sap の計画のための計測（Phase 0 相当）

`brief-common.md` を先に読む。作業場所 `$SS/gcp-left/sap/`。報告 `$G/durable/leftovers/report-sap.md`。

背景: gcp-* ファミリーで SAP on Google Cloud は対象外にし、後日 `gcp-sap` として作ると決めた（`$R/_/local-plans/gcp-skills.md`、`gen_index.py` の OUT_REASON / EXTRA_OUT、gcp-services-index の out-of-scope ページ、gcp-architecture・gcp-hybrid-migration・gcp-vmware-engine の SAP への言及を grep）。
1. 出典の列挙: `docs.cloud.google.com/sap/**` の twin（`<path>.md.txt`）。索引（llms.txt があればそれ、無ければ製品のナビゲーション / sitemap）でページを全件列挙し、カテゴリ（SAP HANA・NetWeaver・S/4HANA・BigQuery Connector for SAP・ABAP SDK for Google Cloud・Google Cloud's Agent for SAP・backup / DR・HA クラスタ（Pacemaker）・Terraform / 自動化・認定 VM・移行 等。実際の構成に従う）ごとのページ数と文字数を出す。取得はレート制限に注意（1 req/s から、429 で後退）。twin は `$SS/gcp-left/sap/twins/` に保存してよい（全件で数百ページ程度なら全件、多ければ標本）。
2. 機械生成の対象: SAP 関連の gcloud グループ・Discovery API・IAM サービスがあるか（`$G/group_map.py`・`product_map.py`・Discovery document 一覧・roles-permissions の取得済みデータを grep。例: workloadmanager は gcp-devops 収録済み、Agent for SAP の権限）。既存スキルとの境界（Workload Manager の SAP 評価は gcp-devops、Compute Engine の認定マシンタイプは gcp-compute、Backup and DR は gcp-storage、BigQuery は gcp-bigquery、VMware Engine は gcp-vmware-engine）を整理する。
3. ABAP SDK for Google Cloud（ABAP のクライアントライブラリ）のリファレンスの所在と規模（docs か GitHub か、クラス数・メソッド数）。SDK 言語方針（JS/TS・Python・Rust）との関係を指摘する。
4. 見積もり: 手書きガイドの選定案（全ページか主要ページか、ページ数）、行数、PR 本数（≤ 4.5k 行・≤ 340KB）。1 スキルで収まるか、分割（例: gcp-sap と gcp-sap-abap-sdk）が要るかの案と理由。他の gcp-* 手書きスキルの実績（ページあたり行数、`gh pr list` で取れる値）を根拠にする。
5. 先例との差: SAP 固有の注意（SAP ノート番号の参照、SAP の商標、認定の版数、ライセンス表記）を、取得した twin から例を引いて列挙する。

PR は出さず、`$R/_/local-plans/` も書かない（main が計画を書く）。
