---
name: gcp-architecture
description: >
  Google Cloud (GCP) の Architecture Center・Well-Architected Framework (旧 Architecture Framework) の設計ガイド。6 柱と AI/ML・Agentic AI・FSI perspective、landing zone、enterprise foundations blueprint (旧 security foundations blueprint)、deployment archetypes、VPC 設計、hybrid / multicloud パターン、Cross-Cloud Network、DR 計画、identity federation、PCI DSS、Migrate to Google Cloud、agentic AI。API は gcp-*、AWS Well-Architected と別。
user-invocable: false
---

# gcp-architecture

Google Cloud (GCP) の Architecture Center（`docs.cloud.google.com/architecture`）の設計ガイドを収録するスキル。製品横断の設計判断（どの構成を選ぶか）を扱い、製品の操作手順・API は扱わない。収録する 23 カテゴリは次の 8 群に分かれる。

- WAF の柱と perspective（7 カテゴリ）: operational excellence・cost optimization・performance optimization・security・reliability・sustainability の 6 柱、AI/ML perspective、Agentic AI perspective、金融サービス（FSI）perspective
- 基盤・landing zone（3 カテゴリ）: deployment archetypes（zonal / regional / multi-regional / global / hybrid / multicloud）、landing zone の設計判断、enterprise foundations blueprint の設計書
- ネットワークと hybrid（4 カテゴリ）: VPC 設計、hybrid / multicloud のパターン、secure networking パターン、Cross-Cloud Network
- 信頼性と DR（2 カテゴリ）: DR planning、infrastructure reliability
- identity（2 カテゴリ）: Cloud Identity / Google Workspace への onboarding と、AD / Microsoft Entra ID との federation
- セキュリティとコンプライアンス（1 カテゴリ）: secure deployment pipelines・secure data environments・context-aware access・PCI DSS
- 移行（3 カテゴリ）: Migrate to Google Cloud の計画と実行、DB 移行とネットワーク
- agentic AI（1 カテゴリ）: design pattern・構成要素の選択・multi-agent / multi-tenant の reference architecture

手書きの 23 カテゴリが合計 221 ページ（各カテゴリに README.md あり）。参照本文は英語（公式ドキュメントの原語）。

**本スキルは手書きのガイドのみで、機械生成ページ（gcloud・REST・IAM）は持たない。** コマンド・メソッド・ロールは各製品のスキルで引く（末尾の「他スキルとの使い分け」）。`samples/` と `scripts/` も無い。

## コード片の例外

本スキルは、リポジトリ規則「個別ページに fenced code を最低 1 つ置く」の**例外**（2026-11-30 のユーザー判断）。Architecture Center と Well-Architected Framework の公式ページはほぼ散文で、関連するコードを借りられる製品ページも無いため。

- コードを載せるのは公式ページ自身にコードがある場合のみで、原文のまま転記している
- fenced code を持つページは 13 ページ。うち 7 ページは WAF の概要・柱ページで、フェンスは公式の WAF Agent Skills の導入コマンド（`npx skills add google/skills ...`）のみ。残る 6 ページは `ccn-nva-ra-architecture` / `dr-scenarios-for-data` / `operation-best-practices-cost-keys-breakglass` / `federating-gcp-with-active-directory-users-groups` / `single-sign-on` / `secure-apps-resources-using-context-aware-access`
- 残る 208 ページは散文のみ。コードの捏造と、無関係なページからの借用はしていない

## 出典と版

- 出典: `docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin する。基準は 2026-11-30 の取得。2026-12-23 に収録済みの全 163 出典を再取得して比較し、更新・追加したページだけ Source 行の取得日が 2026-12-23
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）

## 名称の変更・終了（原文のまま、範囲を限る）

出典は 2026-11-30 取得の twin（301 の項目だけは 2026-12-23 の確認）。

- **enterprise foundations blueprint**: 「The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*) is intended for architects, security practitioners, and ...」。改称のみで blueprint は継続。改称の日付は原文に無い。URL のパスは `blueprints/security-foundations` のまま
- **Well-Architected Framework**: 旧称は Architecture Framework。改称を述べる文も日付も Architecture Center に無く、**確認できていない**。URL のパスは `architecture/framework` のまま。改称のみでフレームワークは継続
- **System Design カテゴリの削除**（August 27, 2024）: 「The System Design category of the Architecture Framework has been removed. The guidance in this category is available in other Google Cloud documentation.」。カテゴリのみの削除で、WAF は継続。移行先のページは原文に書かれていない
- **Jump Start Solutions**: 「The Jump Start Solution apps are no longer maintained.」。停止日の記載は無く、10 ページあるが収録していない。後継の Application Design Center は `gcp-devops` が担当
- **Deployment Manager**（`disaster-recovery-planning/dr-scenarios-for-applications.md` が原文どおり名指し）: 「Support for Google Cloud Deployment Manager was discontinued on April 1, 2026.」「After June 30, 2027, you won't be able to use the Deployment Manager service」。代替の Infrastructure Manager・Terraform は `gcp-iac`
- **Cloud Source Repositories**（`enterprise-foundations-blueprint/blueprint-summary.md` が blueprint の既定のリポジトリとして名指し）: 「Effective June 17, 2024, Cloud Source Repositories isn't available to new customers.」
- **Policy Controller**（`waf-security/implement-shift-left-security.md`）: 「Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027.」
- **出典 URL の 301**（2026-12-23 確認）: 次の 23 出典（27 ページ）は HTML の URL が 301 で転送される。`.md.txt` twin は 2026-12-23 時点で取得できる。廃止の告知文は確認できていないため、ページは残している。転送先はいずれも `/architecture/` 配下
  - `hybrid-multicloud-patterns-and-practices` と配下（9 URL）、`hybrid-multicloud-secure-networking-patterns` と配下（10 URL）、`patterns-for-authenticating-corporate-users-in-a-hybrid-environment` → `hybrid-multicloud`
  - `database-migration-concepts-principles-part-1` / `part-2` → `migrations`
  - `pci-dss-compliance-in-gcp` → `security-iam`

## Google 公式の WAF Agent Skills との関係

Google は WAF のガイドラインを Agent Skills（`google-cloud-waf-*`、6 柱ごと。`npx skills add google/skills ...` で導入する公式配布）としても公開している。本スキルは同じ公式ページを本リポジトリが独自に蒸留したもので、別の配布物。WAF の概要・柱ページには公式の導入コマンドを原文のまま残しているが、本スキルの利用に導入は要らない。導入コマンドがあるのは 6 柱の公式ページで、AI/ML・Agentic AI・FSI perspective のページには無い。

## ディレクトリ構成

```text
skills/gcp-architecture/
  SKILL.md
  references/
    waf-overview-operations-cost-performance/  # 17 ページ: WAF の概要と operational excellence・cost optimization・performance optimization の 3 柱
      README.md
    waf-security/                              # 9 ページ: security の柱
      README.md
    waf-reliability-sustainability/            # 19 ページ: reliability と sustainability の柱
      README.md
    waf-ai-ml-ops-security-cost/               # 7 ページ: AI/ML perspective の概要・operational excellence・security・cost optimization
      README.md
    waf-ai-ml-reliability-performance/         # 8 ページ: AI/ML perspective の reliability・performance optimization
      README.md
    waf-agentic-ai-perspective/                # 8 ページ: Agentic AI perspective の概要・reliability・cost optimization
      README.md
    waf-fsi-perspective/                       # 6 ページ: 金融サービス（FSI）perspective
      README.md
    deployment-archetypes/                     # 10 ページ: 6 アーキタイプの比較と regional deployment on Compute Engine
      README.md
    landing-zones/                             # 7 ページ: landing zone の設計判断
      README.md
    enterprise-foundations-blueprint/          # 11 ページ: enterprise foundations blueprint の設計書（旧 security foundations blueprint）
      README.md
    vpc-network-design/                        # 7 ページ: VPC 設計・landing zone のネットワーク実装・hub-and-spoke
      README.md
    hybrid-multicloud-patterns/                # 13 ページ: hybrid / multicloud の drivers・strategy・architecture patterns
      README.md
    hybrid-multicloud-secure-networking/       # 12 ページ: secure networking patterns と他 CSP との接続
      README.md
    cross-cloud-network/                       # 9 ページ: Cross-Cloud Network の設計と NVA の reference architecture
      README.md
    disaster-recovery-planning/                # 5 ページ: DR planning・building blocks・data / application のシナリオ
      README.md
    infrastructure-reliability/                # 9 ページ: infrastructure reliability guide・scalable and resilient apps
      README.md
    identity-onboarding/                       # 8 ページ: 認証の概要・reference architectures・SSO・onboarding 計画
      README.md
    identity-federation/                       # 9 ページ: federation のベストプラクティス・AD / Entra ID との federation
      README.md
    security-design-compliance/                # 10 ページ: secure pipelines・secure data environments・context-aware access・PCI DSS
      README.md
    migrate-to-google-cloud-plan/              # 10 ページ: Migrate to Google Cloud の get started・assess・foundation・best practices・コスト
      README.md
    migrate-to-google-cloud-execute/           # 10 ページ: データ転送・デプロイ・最適化・AWS / Azure / リージョン間移行の get started
      README.md
    migration-databases-networks/              # 8 ページ: DB 移行の概念と原則・移行のためのネットワーク
      README.md
    agentic-ai-architecture/                   # 9 ページ: agentic AI の design pattern・構成要素・multi-agent / multi-tenant
      README.md
```

各カテゴリ直下の `README.md` は索引表。長い公式ページは自身の見出しに沿って複数ページに分けてあり（同じ `source:` を持つ）、README に連続して並ぶ。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/<category>/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. WAF は柱ごと・perspective ごとにカテゴリが分かれる。柱の概要ページ（`framework.md` / `operational-excellence.md` / `cost-optimization.md` / `performance-optimization.md` / `security.md` / `reliability.md` / `sustainability.md`）から各原則のページへ進む。AI/ML perspective の柱ページは 2 カテゴリに分かれる。Agentic AI perspective は reliability と cost optimization の 2 柱で、`waf-agentic-ai-perspective` にある（design pattern・構成要素・reference architecture は `agentic-ai-architecture`）
5. 旧名で探されたとき: Architecture Framework は Well-Architected Framework、security foundations blueprint は enterprise foundations blueprint（`enterprise-foundations-blueprint`）を引く
6. 製品の gcloud コマンド・REST・IAM ロール・設定手順は本スキルに無い。製品スキルを引く（`gcp-services-index` で製品名から担当を引ける）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Well-Architected Framework の全体像（6 柱・perspective・core principles）を知りたい。operational excellence（SLO・incident 管理・変更の自動化）・cost optimization（FinOps・リソース最適化）・performance optimization（elasticity・modular design）の原則を調べたい | waf-overview-operations-cost-performance | [references/waf-overview-operations-cost-performance/README.md](references/waf-overview-operations-cost-performance/README.md) |
| security の柱（security by design・zero trust・shift-left・preemptive cyber defense・AI の安全な利用・規制とプライバシー・shared responsibility / shared fate）を調べたい | waf-security | [references/waf-security/README.md](references/waf-security/README.md) |
| reliability の柱（SLO・error budget・可用性・graceful degradation・復旧テスト・postmortem）と sustainability の柱（low-carbon region・リソース・ストレージ・ソフトウェアの省エネ）を調べたい | waf-reliability-sustainability | [references/waf-reliability-sustainability/README.md](references/waf-reliability-sustainability/README.md) |
| AI/ML workload の operational excellence・security（データ・パイプライン・プロンプト）・cost optimization の推奨事項を調べたい | waf-ai-ml-ops-security-cost | [references/waf-ai-ml-ops-security-cost/README.md](references/waf-ai-ml-ops-security-cost/README.md) |
| AI/ML workload の reliability（スケーラブルな基盤・MLOps・SLO）と performance optimization（評価・実験基盤・GPU / TPU の設計選択・explainability）の推奨事項を調べたい | waf-ai-ml-reliability-performance | [references/waf-ai-ml-reliability-performance/README.md](references/waf-ai-ml-reliability-performance/README.md) |
| agentic AI workload の reliability（agent の分解・状態とメモリ・circuit breaker・評価と観測・決定的な境界・HITL）と cost optimization（token 削減・hosting・予算と ROI・tool のコスト）の WAF の推奨事項を調べたい | waf-agentic-ai-perspective | [references/waf-agentic-ai-perspective/README.md](references/waf-agentic-ai-perspective/README.md) |
| 金融サービス業（FSI）向けの WAF の推奨事項（規制対応・マルチリージョン・FinOps・性能指標）を調べたい | waf-fsi-perspective | [references/waf-fsi-perspective/README.md](references/waf-fsi-perspective/README.md) |
| deployment archetype（zonal / regional / multi-regional / global / hybrid / multicloud）を比較して選びたい。regional deployment on Compute Engine の reference architecture を知りたい | deployment-archetypes | [references/deployment-archetypes/README.md](references/deployment-archetypes/README.md) |
| landing zone の設計判断（identity onboarding・リソース階層・ネットワーク設計・認証情報と data exfiltration・監視・暗号化）を決めたい | landing-zones | [references/landing-zones/README.md](references/landing-zones/README.md) |
| enterprise foundations blueprint（組織構造・認証認可・ネットワーク・detective / preventative controls・デプロイ方式・運用）の設計を調べたい。旧名 security foundations blueprint で探されたとき | enterprise-foundations-blueprint | [references/enterprise-foundations-blueprint/README.md](references/enterprise-foundations-blueprint/README.md) |
| VPC 設計のベストプラクティス（アドレス・Shared VPC・複数 VPC の接続・NAT / DNS）、landing zone のネットワーク設計の実装、hub-and-spoke トポロジーを調べたい | vpc-network-design | [references/vpc-network-design/README.md](references/vpc-network-design/README.md) |
| hybrid / multicloud の drivers・strategy・adoption と architecture patterns（tiered hybrid・partitioned multicloud・cloud bursting・business continuity 等）を調べたい | hybrid-multicloud-patterns | [references/hybrid-multicloud-patterns/README.md](references/hybrid-multicloud-patterns/README.md) |
| hybrid / multicloud の secure networking patterns（mirrored・meshed・gated egress / ingress・handover）と他の CSP との接続（VPN・Interconnect）を調べたい | hybrid-multicloud-secure-networking | [references/hybrid-multicloud-secure-networking/README.md](references/hybrid-multicloud-secure-networking/README.md) |
| Cross-Cloud Network の設計（接続・service networking・security）と NVA の reference architecture を調べたい | cross-cloud-network | [references/cross-cloud-network/README.md](references/cross-cloud-network/README.md) |
| DR 計画（RTO / RPO・cold / warm / hot・building blocks・data / application のシナリオ・データ所在地制限下の DR）を調べたい | disaster-recovery-planning | [references/disaster-recovery-planning/README.md](references/disaster-recovery-planning/README.md) |
| infrastructure reliability（リージョン・ゾーン・SLA・aggregate availability・single-zone / multi-zone / multi-region の設計・容量とトラフィック）と scalable and resilient apps を調べたい | infrastructure-reliability | [references/infrastructure-reliability/README.md](references/infrastructure-reliability/README.md) |
| Google の認証モデル・SSO（SAML）・Cloud Identity / Google Workspace のアカウントと組織の計画・onboarding 計画の選び方を調べたい | identity-onboarding | [references/identity-onboarding/README.md](references/identity-onboarding/README.md) |
| identity federation のベストプラクティス（ID マッピング・lifecycle・SSO / MFA）、Active Directory / Microsoft Entra ID との federation、hybrid 環境での社員の認証パターンを調べたい | identity-federation | [references/identity-federation/README.md](references/identity-federation/README.md) |
| secure deployment pipelines・機密データ環境・context-aware access の設計、PCI DSS の compliance scope の縮小と PCI DSS on Google Cloud を調べたい | security-design-compliance | [references/security-design-compliance/README.md](references/security-design-compliance/README.md) |
| Migrate to Google Cloud の進め方（assess / plan / deploy / optimize）・ワークロード評価・基盤の構築・計画の検証・移行コストの最小化を調べたい | migrate-to-google-cloud-plan | [references/migrate-to-google-cloud-plan/README.md](references/migrate-to-google-cloud-plan/README.md) |
| 大規模データの転送・ワークロードのデプロイ方式・移行後の最適化・コンテナ化デプロイの自動化、AWS / Azure / リージョン間移行の get started を調べたい | migrate-to-google-cloud-execute | [references/migrate-to-google-cloud-execute/README.md](references/migrate-to-google-cloud-execute/README.md) |
| DB 移行の概念と原則（CDC・replication・実行フェーズ・fallback）と、移行のためのネットワーク設計（hybrid / multicloud・application delivery・intra-cloud access）を調べたい | migration-databases-networks | [references/migration-databases-networks/README.md](references/migration-databases-networks/README.md) |
| agentic AI の design pattern（single-agent / multi-agent・ReAct・human-in-the-loop）・構成要素（フレームワーク・メモリ・モデル・Agent Runtime）の選択、multi-agent / multi-tenant の reference architecture を調べたい | agentic-ai-architecture | [references/agentic-ai-architecture/README.md](references/agentic-ai-architecture/README.md) |

## 他スキルとの使い分け

製品の操作手順・gcloud・REST・IAM は各製品のスキルが担当する。本スキルは製品を選ぶ・組み合わせる設計判断のガイド。

- `gcp-foundation` — IAM・リソース階層・組織ポリシー・認証 / ADC・課金・クォータ・Workforce Identity Federation の製品ドキュメント。本スキルは landing zone の設計判断と、Cloud Identity / Google Workspace と AD / Entra ID の federation を扱う identity シリーズ
- `gcp-networking` — VPC・Cloud NGFW・Cloud DNS・Cloud NAT・Cloud VPN / Interconnect・Network Connectivity Center・Private Service Connect の手順とコマンド。本スキルは VPC 設計・hub-and-spoke・hybrid の secure networking パターン・Cross-Cloud Network の設計
- `gcp-load-balancing` — Cloud Load Balancing・Cloud CDN・Media CDN の製品ガイド
- `gcp-security` / `gcp-security-compliance` — KMS・Secret Manager・IAP・VPC Service Controls・Cloud Armor・Security Command Center・Assured Workloads などの製品。本スキルは WAF の security の柱・enterprise foundations blueprint・secure pipelines / data environments・PCI の scope 設計
- `gcp-iac` — Terraform・Infrastructure Manager・Deployment Manager の終了。本スキルは blueprint の設計書のみで、terraform-example-foundation の実装は扱わない
- `gcp-observability` — Cloud Logging・Cloud Monitoring・Service Health
- `gcp-gke` — GKE・Fleet・Policy Controller
- `gcp-compute` — Compute Engine・MIG・Batch
- `gcp-run` — Cloud Run・App Engine
- `gcp-storage` — Cloud Storage・Backup and DR・Storage Transfer Service。本スキルは製品横断の DR planning のみ
- `gcp-databases-relational` / `gcp-databases-nosql` — Cloud SQL・AlloyDB・Spanner・Firestore・Bigtable・Memorystore・Database Migration Service
- `gcp-bigquery` / `gcp-data-pipelines` — BigQuery・Dataflow・Managed Service for Apache Spark（旧 Dataproc）等
- `gcp-agent-platform` / `gcp-agent-platform-ml` — Gemini・Agent Runtime・Agent Platform の ML 運用。本スキルは WAF の AI/ML・Agentic AI perspective と agentic AI の設計判断のみ
- `gcp-devops` — Cloud Build・Artifact Registry・Cloud Deploy・Application Design Center（Jump Start Solutions の後継）
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `feature-sliced-design` / `android-architecture` — アプリ内部の architecture。本スキルのクラウド設計とは別
- AWS Well-Architected Framework・Azure Well-Architected Framework は別のフレームワークで、本スキルは Google Cloud の Well-Architected Framework のみ

## 対象外・後日の候補

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/architecture 配下）。

- `migrate-across-regions` のうち `design-resilient-single-region-environments` と `prepare-data-and-batch-workloads`。後日の候補
- 製品横断の reference architecture 97 ページ（AI の RAG・agentic / 生成 AI の use case・AI のネットワーク、identity の deploy 手順の一部、アプリ開発・データ・可用性・ストレージ・hybrid の各種ガイド）は容量のため見送り。後日の候補
- `disaster-recovery`（Architecting for cloud infrastructure outages）の 99 製品の DR 付録（Appendix: Product reference）
- identity の deploy 手順 17 ページ（AD / Entra ID / Okta / Keycloak との連携の構築手順）と partners 配下の 15 ページ（第三者製品）
- AWS からの製品対ごとの移行（原文は 8 ページ。Azure の製品対のガイドは Architecture Center の外の googlecloudplatform.github.io/cloud-solutions にあり、収録しない）のうち EC2・EKS の 2 件は `gcp-hybrid-migration` に収録し、S3・Lambda・RDS / Aurora を含む残りは収録しない。Migration Center・Migrate to VMs・Migrate to Containers・Google Distributed Cloud connected も同スキルの範囲。VMware Engine の blueprint は `gcp-vmware-engine`、Database Migration Service は `gcp-databases-relational`
- Apigee のベストプラクティスは `gcp-apigee`（`apigee-advanced-api-security`・`apigee-yaml-proxy-ai-gateway`）に収録。Apigee の provisioning と hybrid の運用は `gcp-apigee-ops`、API Gateway・Cloud Endpoints・API hub は `gcp-api-management`
- 特定製品 1 つの構築手順（`*/deployment`、GKE・BigQuery・Cloud Logging 等）、Jump Start Solutions（no longer maintained）、printable / one-page-view 版、release notes
- 料金（各ページは公式が示す価格ページへの言及のみ）

## 鮮度・ライセンス・既知の制約

- 取得日: 基準は 2026-11-30、更新・追加したページは 2026-12-23（`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- 23 カテゴリはすべて公式ガイド由来の手書きで、機械生成層は無い
- 公式の URL パスは旧名のまま（`architecture/framework`、`blueprints/security-foundations`）。各ページの `source:` はその URL
- 推奨事項は公式の条件（対象ワークロード・エディション・リージョン・Preview 等）付きで書かれている。条件を外して一般化しない
- 新しいガイド・改訂は公式ページと Architecture Center の release notes で確認する
