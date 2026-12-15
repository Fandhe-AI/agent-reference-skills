# gcp-security-compliance: 対象外（収録範囲の外）

SKILL.md から分けた節。原文のまま置いている。

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金（取得していない）。SCC は https://cloud.google.com/security-command-center/pricing、他のプロダクトは各プロダクトの pricing ページ（最終 URL は公式で確認）
- SCC の検出結果ごとの個別ページ（`security-command-center/docs/findings/` 配下 215 件。検出器のカタログ）
- SCC Enterprise 専用機能（ケース・プレイブック・SecOps・SIEM / SOAR 設定・AWS / Azure 接続など 36 ページ）。ティアの説明と告知だけ `scc-overview-tiers/service-tiers.md` と `deprecations.md` にある
- SCC 版 Assured OSS（`aoss-*`）。Assured OSS 本体は `gcp-security`。SCC 版は対応パッケージの一覧が大半のため未収録
- 単独で非常に長いため未収録のページ: SHA の検出結果ごとの修正手順（`how-to-remediate-security-health-analytics-findings`）・Assured Workloads の Cloud Control / フレームワーク / 対応プロダクトの一覧（`cloud-control-reference`・`framework-reference`・`supported-products`）・Compliance Manager のフレームワーク / Cloud Controls の一覧（`compliance-manager-frameworks`・`compliance-manager-cloud-controls`）・Container Threat Detection の使い方とテスト・Model Armor のプロンプトと応答のサニタイズ（`sanitize-prompts-responses`、言語別コード）・フロア設定（`configure-floor-settings`）・Assured Workloads フォルダの作成（`create-folder`）
- Model Armor の画像のスクリーニング（`model-armor/screen-images`。Markdown 版が取得できなかった）
- Sovereign Controls by Partners のパートナー向けガイド（`sovereign-partners/guides/**` 16 件。公式ページが取得できなかった）と旧 T-Systems Sovereign Cloud
- Assured Workloads のコントロールパッケージの大半（FedRAMP・CJIS・ITAR・各国のデータ境界等。IL4 と EU Data Boundary のみ収録）。Access Approval・Key Access Justifications・Access Transparency・Audit Manager・Risk Manager・Sovereign Controls のデータ境界（イタリア・サウジアラビア等）の一部ページ
- Secure Access Connect・Google Cloud のセキュリティのホワイトペーパー・コンプライアンス提供物の紹介
- Secured Landing Zone（公式ガイドが sitemap に無く、IAM ロールのみ `references/iam/securedlandingzone.md`）
- `gcloud kms`・鍵・シークレット・証明書・IAP・VPC Service Controls・Cloud Armor のガイド（`gcp-security`）
