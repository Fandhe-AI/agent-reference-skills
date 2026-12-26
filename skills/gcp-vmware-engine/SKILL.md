---
name: gcp-vmware-engine
description: >
  Google Cloud (GCP) の Google Cloud VMware Engine (GCVE)。private cloud・stretched / 単一ノード・ve1 / ve2 node types・VCF ライセンス (BYOL 必須化)・VMware Engine network・network policy・VPC peering・DNS binding・NFS datastore・vSAN 暗号化・vTPM・DR (SRM / JetStream)・HCX・VMware solution (VCF BYOL)、gcloud vmware、REST vmwareengine、IAM。移行全般は gcp-hybrid-migration
user-invocable: false
---

# gcp-vmware-engine

Google Cloud (GCP) の Google Cloud VMware Engine のスキル。収録範囲は次のとおり。

- 概念（private cloud・Oracle ワークロードのサポート・node types（ve1 / ve2）・VMware コンポーネントのバージョン・権限モデル・セキュリティ・可用性・メンテナンス・VLAN / subnet・VPN gateway・移行とバックアップの選択肢）
- private cloud の作成・管理（単一ノード、capacity allocations、autoscale、ネットワーク要件）
- 運用（削除と復元、stretched private cloud、solution user、vCenter / NSX Manager のアクセス、identity source、ve1 ハードウェアからの移行、Update center、既知の問題）
- ネットワーク（VMware Engine network、private connections、VPC peering、network policy、external access rule、外部 IP、subnet、オンプレミス接続）
- DNS・インターネットアクセス・NFS datastore
- ワークロード移行（HCX、NSX Layer 2 stretch）・監視（syslog、Cloud Monitoring agent、Google SecOps）・カスタム組織ポリシー・ベストプラクティス
- セキュリティ・DR・ブループリント（vSAN 暗号化、vTPM、SRM、JetStream、Architecture Center のブループリント、高度なネットワークセキュリティ）
- VMware solution（VCF を利用者自身がベアメタルノード上に構築・運用するセルフマネージドの構成。BYOL。アーキテクチャ・ノードネットワーク・容量・Terraform デプロイ）

機械生成の層として、gcloud `vmware` グループ、REST `vmwareengine` API、メッセージスキーマ、IAM ロール・権限（`vmwareengine`、2 ファイル）を収録する。

名称に関する補足: HCX や VMware Live Recovery（`migrate-workloads.md` に「formerly Site Recovery Manager」の記述あり）など VMware 側の製品名は原文のまま。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **VMware Engine（マネージドサービス）と VMware solution（セルフマネージドの VCF）は別の構成**（VCF のライセンスはどちらも BYOL）。後者は `references/vmware-solution-vcf/` に分けてあり、モデルの違いは `overview.md` の比較で確認する
- **2027-06-30 から VMware Engine も VCF の BYOL が必須**（2026-11-24 の告知）。新規の容量は 2025-11-01 からすでに BYOL のみ（2025-10-15 以前に購入した新規ノード分の CUD を除く）で、オンデマンドのクォータは告知時点の使用量までに制限された。期限・node type ごとの必要ライセンス数・不足時の扱いは `vmware-engine-private-clouds/vcf-license-management.md` を確認する。ライセンス込みの CUD は原則として新規販売を終了している
- **ve1 と ve2 の node types を取り違えない**。`node-types.md` でリージョン・課金を確認する
- **VMware Engine network は standard（global）と legacy（regional）で挙動が異なる**（DNS を含む）。`vmware-engine-networking/` の各ページで前提を確認する
- **Preview 機能がある**（capacity allocations / placement groups、JetStream DR 等）。各ページの表記を確認する
- 「elevate privilege」の旧記述は原文に残る。現在は solution user でのサインインに置き換わっている（下記）
- `gcloud vmware` はリリーストラックごとにコマンドが異なる。`references/gcloud/vmware/README.md` で確認する

## 非推奨・終了（原文のまま、範囲を限る）

出典は `data/lifecycle.json` の `vmwareengine` エントリと該当ページの Notes の `- Deprecated:` 行。取得 2026-11-30。

- **第 1 世代 `ve1` ハードウェア**（`migrate-ve1-hardware.md`）: 「Google Cloud is retiring first-generation `ve1` hardware on a rolling basis as the physical infrastructure reaches the end of its useful life.」。対象は `ve1` ハードウェアのみで、`ve2` は対象外。製品全体の終了告知は無い（lifecycle の status は active）。lifecycle の dates は「targeted EoL notifications begin rolling out in Q1 2026」
- **Elevate privilege**: release notes（2023-11-14）は「Elevate privilege option is no longer available. You can sign in using one of the solution users to perform elevated privileges actions.」。`permission-model.md`・`security.md`・`manage-stretched-private-cloud.md` の旧記述は原文のまま残し Notes に明記
- **StratoZone**（`migrate-workloads.md` の Notes）: 「StratoZone reached end of sale on July 30, 2024, and was shut down on September 30, 2024.」。移行評価は gcp-hybrid-migration の Migration Center

## ディレクトリ構成

```text
skills/gcp-vmware-engine/
  SKILL.md
  references/
    gcloud/                                 # 機械生成: gcloud 593.0.0 の help（vmware グループ）
      README.md
      vmware/
        README.md
        vmware-<group>.md
    rest/                                   # 機械生成: Discovery 由来のメソッド表
      README.md
      vmwareengine/
    rest-schemas/                           # 機械生成: メッセージスキーマ（98 スキーマ）
      README.md
      vmwareengine/
    iam/                                    # 機械生成: IAM roles-permissions
      README.md
      vmwareengine-1.md vmwareengine-2.md
    vmware-engine-overview-concepts/        # 11 ページ
    vmware-engine-private-clouds/           # 7 ページ
    vmware-engine-private-cloud-operations/ # 9 ページ
    vmware-engine-networking/               # 9 ページ
    vmware-engine-dns-internet-nfs/         # 6 ページ
    vmware-engine-workloads-monitoring/     # 10 ページ
    vmware-engine-security-dr-blueprints/   # 6 ページ
    vmware-solution-vcf/                    # 8 ページ
```

手書きの 8 カテゴリが合計 66 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/vmware/` は `gcloud vmware` の 88 コマンド（リリーストラック合算）。ファイルは `vmware-<group>.md`（announcements / datastores / dns-bind-permission / locations / network-peerings / network-policies / networks / node-types / operations / private-clouds-* / private-connections）
- `references/rest/` `references/rest-schemas/` は `vmwareengine` API の 1 本
- `references/iam/` は `vmwareengine-1.md`（7 ロール・権限索引 113 行）と `vmwareengine-2.md`（権限索引 7 行）。権限は両方のファイルを grep する

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. gcloud コマンド → `references/gcloud/vmware/README.md` で目的のグループ（`private-clouds` 配下は操作ごとに分かれる）を選ぶ
3. REST（メソッド・パス・パラメータ）→ `references/rest/vmwareengine/vmwareengine.md`、メッセージ型 → `references/rest-schemas/vmwareengine/vmwareengine.md`
4. IAM ロール・権限 → `references/iam/README.md` から引く。`vmwareengine-1.md` と `vmwareengine-2.md` の両方を確認する
5. VMware Engine か VMware solution（VCF）かが不明なとき → `vmware-solution-vcf/overview.md` の比較から入る
6. 移行の計画・評価全般（Migration Center / Migrate to VMs）は本スキルの範囲外。VMware VM の HCX 移行手順だけが `vmware-engine-workloads-monitoring/` にある

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud vmware` のコマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| VMware Engine API の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| VMware Engine API のメッセージ型・enum を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| VMware Engine の IAM ロール・権限を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| 概要・Oracle ワークロードのサポート・node types（ve1 / ve2）・ESXi / vCenter / vSAN / NSX / HCX のバージョン・権限モデル・責任分担・可用性・メンテナンス・VLAN / subnet・VPN gateway | vmware-engine-overview-concepts | [references/vmware-engine-overview-concepts/README.md](references/vmware-engine-overview-concepts/README.md) |
| private cloud の作成・単一ノード・ノードやクラスタの追加削除・capacity allocations・VCF ライセンス（BYOL 必須化の期限・必要数・キーの登録）・autoscale・CIDR / ファイアウォールポート要件 | vmware-engine-private-clouds | [references/vmware-engine-private-clouds/README.md](references/vmware-engine-private-clouds/README.md) |
| private cloud の削除と復元・stretched private cloud・solution user・vCenter / NSX Manager のアクセス・identity source・ve1 ハードウェアからの移行・Update center・既知の問題 | vmware-engine-private-cloud-operations | [references/vmware-engine-private-cloud-operations/README.md](references/vmware-engine-private-cloud-operations/README.md) |
| VMware Engine network・private connections・VPC peering・network policy・外部アクセスルール・外部 IP・subnet・オンプレミス接続 | vmware-engine-networking | [references/vmware-engine-networking/README.md](references/vmware-engine-networking/README.md) |
| ワークロードのインターネットアクセス・DNS binding・Management DNS・オンプレミス DNS・NFS datastore | vmware-engine-dns-internet-nfs | [references/vmware-engine-dns-internet-nfs/README.md](references/vmware-engine-dns-internet-nfs/README.md) |
| VMware VM の移行（HCX）・NSX Layer 2 stretch・syslog 転送・Cloud Monitoring agent・Google SecOps・カスタム制約・ネットワーク / 移行 / コンピュート / コストのベストプラクティス | vmware-engine-workloads-monitoring | [references/vmware-engine-workloads-monitoring/README.md](references/vmware-engine-workloads-monitoring/README.md) |
| セキュリティのベストプラクティス・vSAN 暗号化（GMEK / CMEK / 外部 KMS）・vTPM・SRM / JetStream による DR・ブループリント・NGFW / DDoS / SSL オフロード | vmware-engine-security-dr-blueprints | [references/vmware-engine-security-dr-blueprints/README.md](references/vmware-engine-security-dr-blueprints/README.md) |
| VMware solution（セルフマネージドの VCF、BYOL）の概要・アーキテクチャ・ノードネットワーク・容量管理・コンソール / Terraform デプロイ・VCF appliance 追加・既知の問題 | vmware-solution-vcf | [references/vmware-solution-vcf/README.md](references/vmware-solution-vcf/README.md) |

## 他スキルとの使い分け

本スキルを含む 5 スキルの分割で担当を分ける。

- `gcp-hybrid-migration` — 移行全般（Migration Center・Migrate to Virtual Machines 等）。VMware Engine への HCX 移行手順の一部だけ本スキル
- `gcp-api-management` / `gcp-apigee` / `gcp-apigee-ops` — API 管理系（本スキルとは無関係）
- `gcp-networking` — VPC・Cloud DNS・Cloud VPN・Cloud Interconnect・Cloud NAT・Private Service Connect。本スキルは VMware Engine 側の設定のみ
- `gcp-load-balancing` — Cloud Load Balancing。本スキルの NEG・ロードバランサ併用は各ガイドの範囲のみ
- `gcp-security` — Cloud KMS・VPC Service Controls・Cloud Armor。vSAN 暗号化の CMEK や VPC Service Controls は本スキルのガイドの範囲のみ
- `gcp-security-compliance` — Security Command Center・Assured Workloads 等
- `gcp-compute` — Compute Engine・Cloud TPU・Bare Metal Solution・Oracle Database@Google Cloud。VMware solution のベアメタルノードのデプロイは本スキル
- `gcp-gke` — GKE・Fleet
- `gcp-run` — Cloud Run・App Engine
- `gcp-devops` — Cloud Build・Artifact Registry・Cloud Deploy
- `gcp-iac` — Infrastructure Manager・Terraform on Google Cloud。VCF の Terraform デプロイは本スキル
- `gcp-storage` — Cloud Storage・Filestore・NetApp Volumes・Backup and DR。NFS datastore と JetStream の Cloud Storage 連携は本スキルのガイドの範囲のみ
- `gcp-databases-relational` — Cloud SQL・Database Migration Service 等
- `gcp-observability` — Cloud Logging・Cloud Monitoring。本スキルは VMware Engine 側の転送設定のみ
- `gcp-foundation` — IAM 全般・組織ポリシー・ADC
- `gcp-client-libraries` — クライアントライブラリ共通パターン
- `gcp-architecture` — Architecture Center の設計ガイド。VMware Engine のブループリントは `vmware-engine-blueprint.md` に収録
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金・クォータ・SLA・release notes
- Google Distributed Cloud の air-gapped 構成（`decisions.md` の判断。`gcp-gke` の software only の方針と同じ）
- SAP 関連（SAP HANA・NetWeaver 等は `gcp-sap`、ABAP SDK・BigQuery Connector for SAP は `gcp-sap-apps`）
- AWS などの他クラウドの製品対の移行と、移行全般（`gcp-hybrid-migration`）
- VMware 側の製品ドキュメント（vSphere・NSX・vSAN・HCX・VCF の一般的な操作手順）
- 収録していない主なガイド群: 上記カテゴリの範囲外のページ（収録範囲は各カテゴリ README を正とする）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-12-24（VCF ライセンスと BYOL 必須化に関する記述。各ページの `Source:` 行が正）、他のガイドは 2026-11-30（`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14（IAM roles-permissions）
- gcloud は 593.0.0 の help（グループ `vmware`、2026-11-30 生成）、REST は `google-api-python-client` v2.202.0 同梱の Discovery document（commit `ff24987`）
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 8 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した場合、コードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に元の記述を残す
- Discovery の説明文の誤りは REST ページの Notes で訂正している。新しいメソッド・機能は公式 reference で確認する
