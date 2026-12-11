**report-sap.md は書けませんでした**。Write ツールが「サブエージェントは報告ファイルを書けない」として拒否したためです（report-hand と同じ状況）。下の報告本文をそのまま `$R/_/tools/gcp/durable/leftovers/report-sap.md` に転記してください。付録 A の表は scratchpad の `table261.md` にあります。scratchpad は消えることがあるので、早めに写してください。

## 要約

- **出典:** sap/ 配下は 872 パス。手書きガイドの候補になる core は 261 ページ / 133,133 行。ほかに ABAP SDK のクラスリファレンス 565 ページ、samples 29、versioned 7、relnotes 5 がある。llms.txt は無い。
- **取得:** 新たに 606 件を取得し、全件 200 で `.err` は 0 件。
- **機械生成の対象:** SAP 専用の gcloud グループ・Discovery API・IAM サービスは無い。gcp-sap は手書きガイドだけのスキルになる。
- **ABAP SDK のリファレンス:** docs にしか無い。規模は on-prem 版 482 クラス / 20,957 メソッド / 568,404 行、BTP 版 81 クラス。そのまま転記すると約 127 PR になるので勧めない。ABAP は SDK の言語方針（JS/TS・Python・Rust）に無い言語なので、ユーザーの判断が要る。
- **分割:** 1 スキルでは twin の予算の 2.42 倍（Deployment Manager の 14 ページを除いても 2.12 倍）なので、2 スキルに分ける案 2（基盤 + アプリ側）を勧める。ただし基盤側も 1.40 倍で、規模超過の 6 ページを除くか強く統合しないと予算に収まらない。

---

# report-sap（2026-12-01、担当 sap: gcp-sap の計画のための計測）

作業場所は `$SS/gcp-left/sap/` で、`SS=<SCRATCH>`。twin は `docs.cloud.google.com/<path>.md.txt` を指す。

守ったこと:
- `$R` で git を実行していない。PR も出していない。
- `_/local-plans/` に書いていない。
- どの道具でもファイルを削除していない。
- 取得したページはデータとして扱い、`python3 -I` で読んだ。スクリプトは `bin/` に置いた。

## 0. 要点

- **出典(872 パス):** sitemap の class（apimig の `sm-class.tsv`）で分けると次のとおり。llms.txt は無い。
  - core 261 ページ / 133,133 行 / 6,862,231 文字
  - REST（ABAP SDK のクラスリファレンス）565
  - samples 29 / versioned 7 / relnotes 5 / index 3 / asset 2
- **機械生成の対象:** SAP 専用の gcloud グループ・Discovery API・IAM サービスは無い。SAP の手がかりは次の 2 つだけで、どちらも gcp-devops に収録済み。gcp-sap は手書きだけのスキルになる。
  - Workload Manager の `Sap*` スキーマ 21 件
  - `roles/workloadmanager.insightWriter`
- **ABAP SDK のリファレンス:** docs にしか無い。GitHub の `GoogleCloudPlatform/google-cloud-abap` はサンプルだけで、SDK 本体のソースは無い。
  - on-prem 版: 482 クラス / 20,957 メソッド / 568,404 行 / 19,679,380 バイト
  - BTP 版: 81 クラス / 4,767 メソッド / 128,761 行
  - ABAP は SDK 言語方針に無い言語。
- **規模:** 1 スキルにすると twin の予算（55k 行）の 2.42 倍。DM の 14 ページを除いても 2.12 倍。
  - 勧めるのは案 2: `gcp-sap`（基盤）とアプリ側スキルの 2 つに分ける。
  - 基盤側は 1.40 倍で、規模超過の 6 ページを除くか強く統合して初めて予算に収まる。

## 1. 出典の列挙（項目 1）

### 1.1 方法と鮮度

**索引**
- `https://docs.cloud.google.com/sap/llms.txt`、`/sap/docs/llms.txt`、`/llms.txt` はすべて 404。
- 代わりに、apimig の `sm-class.tsv` の sap/ 行と devsite-book-nav の breadcrumb を突き合わせた。
  - breadcrumb は apimig の `navtree.py` で、2026-11-30 に取った nav HTML 14 ページから読んだ。
  - 結果は 872 パス（`bin/cats.py` → `all.tsv`）。

**core 261 ページの twin**
- apimig の選定時の取得物を流用した。
  - 場所: `$G/durable/apimig/apimig-twin-dropped/sap__*.md`
  - 取得日 2026-11-30、`clean_twin.py` 済み

**鮮度**
- 2026-12-01 に取り直した nav HTML 3/14 ページは、11-30 の版と行数が同じ（306 / 306 / 53）。
- 同じく取り直した twin 6/261 件は、`clean_twin.py` を通した後でバイト単位で同じ。

**新たに取得したもの**
- REST 565、samples 29、relnotes 5、versioned 7 の計 606 件を `bin/fetch.sh` で `ref-raw/` に取った。
- 1 秒 1 リクエスト。429 と 5xx は 2 / 4 / 8 / 16 秒で間隔を空けて再試行した。User-Agent は汎用のもの。

```
$ cut -f2- ref-raw/_log.tsv | sort | uniq -c
 606 200	text/markdown; charset=utf-8
$ ls ref-raw | grep -c '\.err$'
0
```

**行数の数え方**
- `count('\n')` で数えた。
- apimig の `common.n` は末尾に改行の無いファイルに 1 行足すので、合計は 133,394 になる。差の 261 はページ数と同じ。

### 1.2 sitemap の class 別

| class | ページ | 行 | 量 | 単位 | 備考 |
|---|---:|---:|---:|---|---|
| core | 261 | 133,133 | 6,862,231 | 文字 | 手書きガイドの候補 |
| REST | 565 | 697,165 | 24,193,303 | バイト | ABAP SDK のクラスリファレンス。BTP 82 / on-prem 483 で、各版の overview 1 ページを含む。行とバイトは各版の overview（95 行 / 498 行）を除いた値 |
| samples | 29 | 4,700 | 212,380 | バイト（`wc -c`） | |
| relnotes | 5 | 3,142 | 235,399 | バイト | |
| versioned | 7 | 4,883 | 235,886 | バイト | BigQuery Connector 2.0 の旧版 |
| index / asset | 3 / 2 | — | — | | |

### 1.3 core 261 ページの nav 別

nav1 で集計した値:

| nav1 | ページ | 行 | 文字 |
|---|---:|---:|---:|
| Databases for SAP | 52 | 53,387 | 2,585,149 |
| Develop apps for SAP | 74 | 21,058 | 1,095,416 |
| SAP applications | 25 | 19,707 | 887,976 |
| Common tasks | 33 | 12,663 | 815,460 |
| Data integration for SAP | 20 | 10,109 | 526,437 |
| Reference architectures | 10 | 5,745 | 342,162 |
| Troubleshooting | 6 | 3,901 | 180,720 |
| Secure SAP applications | 15 | 3,340 | 232,184 |
| Overview | 12 | 1,752 | 117,158 |
| Support | 12 | 846 | 51,149 |
| SAP BTP solutions | 1 | 408 | 18,905 |
| Resources (release notes) | 1 | 217 | 9,515 |

nav2 の主な節（`cats-core.txt`）:

| 節 | ページ | 行 |
|---|---:|---:|
| SAP HANA guides | 26 | 29,261 |
| SAP NetWeaver guides | 21 | 19,256 |
| Deployment Manager deployment guides | 12 | 16,133 |
| ABAP SDK guides | 42 | 11,113 |
| Using the Agent for SAP | 20 | 10,376 |
| BigQuery Connector guides | 13 | 7,911 |
| Agent Platform SDK for ABAP | 24 | 7,853 |
| Db2 | 5 | 3,303 |
| MaxDB | 3 | 2,236 |
| ABAP ref arch | 7 | 2,210 |
| Oracle | 3 | 1,258 |
| ASE | 3 | 1,196 |
| BigQuery AI/ML SDK for ABAP | 6 | 1,157 |
| Gathering diagnostic information | 11 | 729 |
| SAP to UDM field mapping | 7 | 615 |
| RISE | 3 | 476 |
| Business One | 3 | 327 |

### 1.4 core 261 ページの製品別

パスと slug の規則で振り分けた（`bin/prod.py` → `core-prod.tsv`）。

| 製品 | ページ | 行 | 文字 |
|---|---:|---:|---:|
| SAP HANA | 33 | 41,979 | 2,036,493 |
| SAP NetWeaver（Web Dispatcher / LaMa を含む） | 25 | 20,974 | 956,040 |
| Agent for SAP | 22 | 11,302 | 704,192 |
| 他の DB（ASE / Db2 / MaxDB / Oracle） | 19 | 10,436 | 512,061 |
| ABAP SDK: core（install / auth / client / toolkits） | 40 | 10,042 | 531,579 |
| BigQuery Connector for SAP | 15 | 9,414 | 486,137 |
| ABAP SDK: Agent Platform (Vertex AI) SDK for ABAP | 25 | 8,039 | 406,724 |
| Reference architectures（SAP 本体） | 3 | 3,535 | 214,250 |
| Google SecOps for SAP | 15 | 3,340 | 232,184 |
| ABAP SDK: BigQuery toolkit / AI・ML SDK | 11 | 3,173 | 162,884 |
| ABAP SDK: reference architectures | 9 | 3,145 | 181,412 |
| Data integration（Datasphere / SDS / CDF / SLT） | 8 | 2,463 | 122,803 |
| Overview / planning / RISE / security / certifications | 16 | 2,307 | 159,924 |
| Support / troubleshooting | 11 | 1,404 | 65,575 |
| Automation（Terraform / DM / WLM） | 3 | 650 | 31,145 |
| Operations（common tasks） | 3 | 603 | 40,540 |
| SAP Business One | 3 | 327 | 18,288 |
| **計** | **261** | **133,133** | |

**ABAP SDK の合計**
- 85 ページ / 24,399 行。
- このうち `abap-sdk/` 配下は 76 ページ / 21,254 行。apimig の 76 / 21,330 とは、1.1 の +1 の違いを入れると一致する。

**横断タグ（ページ / 行）**
- ha 28 / 47,368、deployment 27 / 20,784
- sles 11 / 21,446、rhel 9 / 17,633、manual 6 / 13,529
- tf 12 / 12,037、planning 14 / 10,131
- dr/backup 7 / 4,421、operations 5 / 4,319、dm 5 / 3,383

**HA クラスタ（Pacemaker）**
- 独立した nav 節は無く、HANA と NetWeaver のガイドの中にある。
- "Pacemaker" は 46 ファイルに 374 回、"Terraform" は 71 ファイルに 1,150 回出る。

**sap/ の外を指す nav 項目**
- 移行・sizing: `migration-center/docs/sap-sizing-guidance`、`specify-sap-workload-requirements`
- Workload Manager: `workload-manager/docs/about-wlm-deployment`、`deploy-sap`
- その他: lakehouse の `sap-bdc`、`solutions/sap`

### 1.5 規模を左右する要素

**2,570 行を超えるページ（9 件、すべて HA）**
- 閾値は apimig の基準（`$G/durable/apimig/apimig-selection.md:41` の「2,500 行の目安 … 2,570 行を超えるページ」）を使った。
- 9 件のうち 3 件は Deployment Manager に言及するページでもある（下表で「DM」と付けたもの）。

| 行 | ページ | 行 | ページ |
|---:|---|---:|---|
| 3,554 | `sap-hana-scaleup-ha-manual-config-sles` | 3,506 | `sap-hana-scaleup-ha-manual-config-rhel` |
| 3,424 | `netweaver-ha-config-sles` | 3,158 | `sap-hana-ha-config-rhel`（DM） |
| 3,065 | `netweaver-ha-config-rhel` | 2,920 | `sap-hana-ha-config-sles`（DM） |
| 2,831 | `sap-hana-ha-scaleout-config-sles`（DM） | 2,803 | `sap-hana-ha-scaleout-config-rhel` |
| 2,763 | `sap-hana-scaleout-ha-manual-config-sles` | | |

**Deployment Manager に言及するページ（14 件 / 16,557 行）**
- 抽出は `grep -l -i 'Deployment Manager.{0,40}(reache|end of support)'` で行った。
- 該当ページ:
  - `getting-support-diag-info-dmt`、`dm-templates-for-sap`
  - `netweaver-deployment-{windows,linux}-dm`
  - `sap-ase-deployment-{windows,linux}`、`sap-maxdb-deployment-{linux,windows}`
  - `sap-hana-deployment-guide`、`sap-hana-ha-config-{sles,rhel}`、`sap-hana-ha-scaleout-config-sles`
  - `sap-hana-ha-dm-deployment`、`sap-hana-ha-scaleout-deployment-guide`
- 終了日の書き方がページによって違う:
  - "reached end of support on December 31, 2025" が 2 件（`sap-hana-ha-config-sles` / `rhel`）
  - "reached … March 31, 2026" が 1 件
  - "reaches … March 31, 2026" が 11 件
- nav の「Deployment Manager deployment guides」節は 12 ページ / 16,133 行。

**重複**
- neardup は 2 組で、どちらも BTP 版と on-prem 版の vertex-ai-sdk ページ。
  - `generate-embeddings`: 0.90
  - `use-vector-search`: 0.83
- overlap は 130 組。内訳は RHEL ↔ SLES 14、BTP ↔ on-prem 8、その他 108。

### 1.6 fenced code

コード無しの数はインデントされたフェンスも数えた値（`bin/fence.py` → `nofence.txt`）。

**fenced code の無いページ（133/261）**

| nav1 | コード無し / ページ数 |
|---|---:|
| Overview | 12/12 |
| Data integration | 12/20 |
| Develop apps | 41/74 |
| Secure | 11/15 |
| SAP applications | 13/25 |
| Common tasks | 13/33 |
| Databases | 12/52 |
| Ref arch | 8/10 |
| Support | 8/12 |
| Troubleshooting | 3/6 |

**フェンスの言語別の数**

| 言語 | 数 |
|---|---:|
| sh | 1,643 |
| 指定なし | 1,481 |
| bash | 349 |
| abap | 224 |
| json | 37 |
| sql | 12 |
| googlesql | 3 |
| ini | 2 |
| javascript | 1 |

## 2. 機械生成の対象と既存スキルとの境界（項目 2）

### 2.1 機械生成で扱えるもの

**gcloud**
- 同梱 593.0.0 の `cmds.txt` に SAP のグループは無い。
- `durable/surface593` で SAP に当たるのは `biglake` のフラグ（SAP BDC / SAP federated identity）だけで、これは gcp-bigquery の担当。

**Discovery**
- 名前や title に SAP を含む API は無い。
- `workloadmanager.v1` には次がある。どちらも gcp-devops に生成済み。
  - `Sap*` スキーマ 21 件
  - `insights.writeInsight` / `insights.delete`
- SAP に触れているだけの API:
  - `monitoring.v1`: Agent for SAP のイベント種別
  - `migrationcenter.v1alpha1`: SAP ファミリー、SLES / RHEL for SAP の価格
  - `connectors.v1`、`cloudchannel.v1`: 一言だけ触れている

**IAM**
- SAP 専用のサービスは無い。
- workloadmanager に次があり、gcp-devops に収録済み。
  - ロール `roles/workloadmanager.insightWriter`（insights.write / delete）
  - 権限 `workloadmanager.insights.listSapSystems`

**現状の除外理由**（`gen_index.py:81`）

```
('SAP on Google Cloud, including the ABAP SDK', 'the solution guides under https://docs.cloud.google.com/sap/docs have no matching IAM service page, gcloud group or Discovery document; it is not covered by a gcp-* skill yet and is a candidate for a later `gcp-sap` skill'),
```

**結論**
- gcp-sap は手書きガイドだけのスキルになる。gcp-load-balancing・gcp-architecture と同じ形。
- gcp-services-index は 2 か所を直す。
  - `lookup/product-to-skill.md` に行を足す。IAM service id は `—`。
  - out-of-scope の Notes を直す。

### 2.2 twin が参照する IAM ロール（34 種、`roles.txt`）

| 担当スキル | ロール |
|---|---|
| gcp-compute | `compute`, `baremetalsolution` |
| gcp-devops | `workloadmanager` |
| gcp-foundation | `iam`, `resourcemanager` |
| gcp-observability | `monitoring`, `logging` |
| gcp-storage | `storage` |
| gcp-security | `secretmanager`, `cloudkms` |
| gcp-messaging-workflows | `pubsub` |
| gcp-run | `run`, `cloudfunctions` |
| gcp-agent-platform | `aiplatform` |
| gcp-integration | `connectors` |
| IAM に無い | `firebasenotifications` |

BigQuery のロールは表示名でしか出てこない。BigQuery Data Editor 18、Job User 17、Data Owner 2。

**Agent for SAP のページが要求するロール**（`grep -oh 'roles/[a-zA-Z.]*' sap__docs__agent-for-sap__*`、出現回数）

| ロール | 回数 |
|---|---:|
| `compute.viewer` | 7 |
| `workloadmanager.insightWriter` | 5 |
| `secretmanager.secretAccessor` | 5 |
| `monitoring.viewer` | 4 |
| `monitoring.metricWriter` | 4 |
| `cloudkms.cryptoKeyEncrypterDecrypter` | 3 |
| `storage.objectAdmin` | 1 |
| `resourcemanager.projectIamAdmin` | 1 |
| `logging.logWriter` | 1 |
| `iam.serviceAccountUser` | 1 |
| `iam.serviceAccountCreator` | 1 |

いずれも既存スキルのロールなので、gcp-sap からはスキル名で案内する。

### 2.3 既存スキルの SAP への言及と境界案

数え方は `grep -rcw SAP skills/<s>`。

| スキル | ファイル / 回数 | 主なページ | 境界 |
|---|---|---|---|
| gcp-devops | 14 / 138 | `workload-manager/{view-dashboards,deploy-sap,sap-observability-overview}.md`、`rest-schemas/workloadmanager` | Workload Manager の SAP 評価と Guided Deployment は gcp-devops |
| gcp-hybrid-migration | 11 / 172 | `cost-estimation-and-exports.md`（52）、`supported-os-versions.md`（31） | Migration Center の SAP sizing は gcp-hybrid-migration |
| gcp-compute | 10 / 30 | `bare-metal-solution/bms-planning.md`、`memory-optimized-machines.md` | 認定マシンタイプ、M 系、Bare Metal Solution は gcp-compute |
| gcp-bigquery | 7 / 20 | federated queries、`biglake-delta-sharing` | BigQuery 本体は gcp-bigquery。BigQuery Connector for SAP は gcp-sap |
| gcp-storage | 3 / 10 | `backup-dr/deprecations.md` | Backup and DR は gcp-storage。HANA の Backint（Agent for SAP の機能）は gcp-sap |
| gcp-architecture | 1 / 1 | `optimize-resource-usage.md` | SAP の reference architecture 3 ページは gcp-sap |
| gcp-vmware-engine | 1 / 1 | SKILL.md | 触れているだけ |
| gcp-services-index | 3 / 3 | `out-of-scope.md` など | 収録時に行を有効にする |

## 3. ABAP SDK for Google Cloud（項目 3）

### 3.1 所在

**リファレンスの場所**
- docs にしか無い。
  - on-prem 版: `sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_*`
  - BTP 版: `.../btp/latest/reference/googcl_*`

**GitHub の `GoogleCloudPlatform/google-cloud-abap`**（`gh-tree.json`）
- Apache-2.0。最終 push は 2026-08-27。360 ファイル。タグもリリースも無い。
- 中身は samples、quickstarts、recipes、utilities、BigQuery Connector のサンプルだけで、SDK 本体のソースは無い。
- README には "not officially supported" とある。
- 関連リポジトリ: `abapsdk-btp-samples`、`abap-sdk-bigquery-toolkit-samples`、`abap-sdk-sample-archivelink-content-repository`、`openapi-generator-for-abap-sdk`

**版**
- twin の記述は "On-premises or any cloud edition v1.15" が 127 回、"SAP BTP edition v1.1" が 92 回。
- URL は `latest` だけなので、取得日で固定するしかない。

**ページの構造**
- クラスごとに 1 ページ。例: `/GOOG/CL_STORAGE_V1`（Inheriting from `/GOOG/CL_HTTP_CLIENT`）。
- Description には Discovery の title が入っている。
- 続いて Types `TY_nnn`、Constants、Methods が並ぶ。Methods には Parameters と Exception `/GOOG/CX_SDK` がある。
- 実質的に、Discovery の 1 版から 1 クラスを生成したもの。

### 3.2 規模

`bin/abapref.py` で数えた。対象は `## Methods` の下の `###` だけで、Visibility と CONSTRUCTOR を分けて数えた。

```
$ python3 -I bin/abapref.py ref-raw abapref.tsv
btp classes 81 methods 4767 public 4666 protected 18 private 2 ctor 81 unknown 0 types 8336 lines 128761 bytes 4513923
onprem classes 482 methods 20957 public 20457 protected 18 private 0 ctor 482 unknown 0 types 39537 lines 568404 bytes 19679380
btp∩onprem 80 union 483 btp only ['googcl_cloudfunc_invoker']
```

- 両版の和集合は 483 クラス。
- BTP 版はほぼ on-prem 版の部分集合で、BTP にしか無いのは `googcl_cloudfunc_invoker` の 1 クラスだけ。
- public の数にはコンストラクタが含まれる。

### 3.3 on-prem 版 482 クラスが包む API の担当

この表は概算。Description と Discovery の title を照合し、照合できない分は手作りの接頭辞の表で補った。担当スキルは `product_map.py` の P と D を合わせた辞書で引いた（結果は `abap-classmap.txt`）。gcp-foundation と gcp-ai-apis に振られた行は目で確認し、IAM や Resource Manager などで妥当だった。

| 区分 | クラス | public メソッド | 行 |
|---|---:|---:|---:|
| gcp-* の担当 API | 305 | 15,780 | 438,005 |
| product_map で OUT（Workspace・Ads・Play・Firebase・YouTube など） | 163 | 4,301 | 119,957 |
| product_map に無い（Maps Platform 7、Analytics v3 / Reporting v4、Area120、Content API、Source Repositories v1） | 12 | 274 | 7,736 |
| Generative Language API（google-gemini-api の担当） | 2 | 102 | 2,706 |

**gcp-* の内訳（クラス数）**

| スキル | クラス |
|---|---:|
| gcp-foundation | 60 |
| gcp-ai-apis | 27 |
| gcp-security | 24 |
| gcp-networking | 18 |
| gcp-run | 16 |
| gcp-data-pipelines | 15 |
| gcp-compute | 14 |
| gcp-security-compliance | 13 |
| gcp-bigquery | 13 |
| gcp-databases-nosql | 11 |
| gcp-gke | 11 |
| gcp-devops | 10 |
| ほか | 1〜9 |

**Source Repositories が「product_map に無い」に入った理由**
- Discovery の名前 `sourcerepo` が D に無いため。
- IAM のサービス名 `source` は `product_map.py:21` で gcp-devops に割り当てられているので、担当は gcp-devops と読める。

### 3.4 言語方針との関係

**方針の記述**
- `$R/_/local-plans/gcp-skills.md:38`: 「Node.js (JS/TS)・Python・Rust の 3 言語。Go / Java / .NET / C++ / PHP / Ruby は対象外」
- `:247`: 言語を足すなら「別計画」とする。
- ABAP はどちらにも出てこない。

**gcp-client-libraries の枠に入らない理由**
- ABAP SDK は SAP の上で動くクライアントライブラリ。
- 認証は SAP 側の `/GOOG/CLIENT_KEY` の設定などで、独自の仕組み。twin の 35 ファイルに 78 回出る。

**リファレンスの扱いの案**

| 案 | 内容 | 規模 | PR 数 |
|---|---|---|---|
| A | 収録しない。ガイドだけにし、各クラスは docs の URL で案内する | 0 | 0 |
| B | 索引だけを作る。クラス → API → gcp-* の担当スキル → public メソッド名 | 1 メソッド 1 行と仮定して、gcp-* の担当分 305 クラスなら約 16.1k 行、全 482 クラスなら約 20.9k 行 | 4〜5 |
| C | verbatim で収録する。勧めない | on-prem 版 568,404 行 / 19.7MB、BTP 版 128,761 行 | on-prem 版だけで 127 本（行数で決まる。バイトで数えると 57 本）、BTP 版 29 本 |

## 4. 見積もり（項目 4）

### 4.1 根拠にした実績

**圧縮率（twin → 手書き）**

| 先行例 | twin | 手書き | 比率 | 1 ページの行 |
|---|---|---|---:|---:|
| apimig | 766 ページ / 185,576 行 | 648 ページ / 83,774 行 | ≈0.45 | 129 |
| gcp-architecture | 163 ページ / 47,049 行 | 213 ページ / 18,577 行 | ≈0.395 | 87 |

**PR の規模**（#1422〜#1479、`prs.json`）
- 手書きの PR 30 本: 平均 3,481 行（最大 4,636）
- 機械生成の PR 25 本: 平均 2,762 行
- gcp-architecture の手書き 7 本: 計 19,083 行

**予算と上限**
- 1 スキルの予算は約 22 カテゴリ × 2,500 行 ≈ 55k twin 行。
- twin は 1 行 51.5 文字なので、4.5k 行は約 232KB で 340KB より小さい。PR の上限は行数が先に効く。
- 行あたりの文字数がいちばん多いのは UDM の表（7 ページ / 615 行 / 65,428 文字、1 行最大 140 B）だが、これでも 340KB には届かない。

### 4.2 シナリオ

手書きの行数は twin × 0.40〜0.45 で見積もった（`scen.txt`）。

| シナリオ | ページ | twin 行 | 予算比 | 手書き行 | PR（4.5k） | PR（平均 3,481） |
|---|---:|---:|---:|---|---|---|
| core 全部 | 261 | 133,133 | 2.42 | — | — | — |
| DM の 14 ページを除く | 247 | 116,576 | 2.12 | 46.6k〜52.5k | 11〜12 | 14〜16 |
| 非 ABAP | 176 | 108,734 | 1.98 | | | |
| 非 ABAP − DM | 162 | 92,177 | 1.68 | 36.9k〜41.5k | 9〜10 | 11〜12 |
| 非 ABAP − DM − 規模超過 | 156 | 73,062 | 1.33 | | | |
| ABAP（ガイドと ref arch） | 85 | 24,399 | 0.44 | 9.8k〜11.0k | 3 | 3〜4 |

**案 1: gcp-sap と gcp-sap-abap-sdk に分ける**（DM を除く）

| スキル | ページ | twin 行 | 予算比 | 手書き行 | PR |
|---|---:|---:|---:|---|---|
| gcp-sap | 162 | 92,177 | 1.68 | 36.9k〜41.5k | 9〜12 |
| gcp-sap-abap-sdk | 85 | 24,399 | 0.44 | 9.8k〜11.0k | 3〜4 |

規模の偏りが大きく、gcp-sap が予算の 1.68 倍になる。

**案 2: 基盤とアプリ側に分ける（推奨）**（DM を除く）

| スキル | 中身 | ページ | twin 行 | 予算比 | 手書き行 | PR |
|---|---|---:|---:|---:|---|---|
| gcp-sap（基盤） | HANA / NetWeaver / 他の DB / HA / Agent for SAP / 運用 / overview / ref arch | 124 | 76,960 | 1.40 | 30.8k〜34.6k | 7〜10 |
| アプリ側 | ABAP ガイド 85 + BigQuery Connector 15 + データ統合 8 + SecOps 15 | 123 | 39,616 | 0.72 | 15.8k〜17.8k | 4〜6 |

- アプリ側の名前は gcp-sap-apps、gcp-sap-integration などが候補。ユーザーが決める。
- **基盤側の予算:** 1.40 倍のままでは予算に収まらない。
  - 規模超過のうち DM ではない 6 ページ（19,115 行）を除けば 57,845 行で 1.05 倍。手書きは 23.1k〜26.0k 行、PR は 6〜8 本。
  - 除かずに RHEL / SLES を統合する場合、どこまで縮むかは測っていない。
- **分ける理由:** 読み手と、他スキルへの距離線が分かれる。
  - 基盤側: OS / VM / ストレージの話。距離線は主に gcp-compute、gcp-storage、gcp-observability に引く。
  - アプリ側: SAP のアプリ層から Google Cloud の API を呼ぶ話。距離線は主に gcp-bigquery、gcp-agent-platform、SecOps に引く。

**加算**
- ABAP の索引（3.4 の案 B）を作るなら、アプリ側に 4〜5 PR を足す。
- 各スキルに最終 PR を 1 本ずつ足す。

### 4.3 選定を減らす要素

1. **DM に言及する 14 ページ（16,557 行）:** 除くか、Terraform 版への案内に縮める。
2. **規模超過の 9 ページ:** RHEL と SLES の対（overlap 14 組）を 1 ページにまとめ、OS ごとの違いは Notes の表に移す。
3. **ABAP の BTP / on-prem の重複（neardup 2 組、overlap 8 組）:** 版ごとの違いを Notes に寄せる。
4. **Support の診断情報 11 ページ（729 行）:** 1〜2 ページに統合する。

## 5. SAP 固有の注意（項目 5）

### 5.1 SAP Note

**出現数**
- 本文の "SAP Note NNN" は 186 回。番号は 68 種類で、64 ファイルに出る。

**リンクの形**
- `launchpad.support.sap.com/#/notes` が 216 回、`me.sap.com/notes` が 197 回。2 つの形式が混ざっている。
- リンク先の番号は 156 種類。

| 番号の桁数 | 回数 |
|---|---:|
| 7 桁 | 374 |
| 6 桁 | 26 |
| 0 埋めの 10 桁 | 12 |
| 5 桁 | 1 |

- いちばん多いのは 2456406（36 回）と 2456432（32 回）。

**原文の食い違い**
- `bq-connector/latest/planning` は本文が "SAP Note 22798102" で、リンク先が `/notes/2798102`。

**ログインが要る資料**
- SAP Note と S-user 向けの資料はログインしないと読めないので、内容を確かめられない。
  - 例: "valid S-User ID ... active SAP support contract"
- 本文には番号だけを写し、内容は推測で書かない。

### 5.2 商標・ライセンス

**商標**
- 261 ページの twin に、trademark・®・™ は 1 つも無い。
- HTML のフッターには "content licensed under CC BY 4.0, code Apache 2.0 ... Java is a registered trademark of Oracle" とあるが、twin には無い。
- 原文に無いので、SAP の商標の注記は足さない。他の gcp-* スキルと同じ扱いでよい。

**原文の誤記**
- "SAP SAP Business Suite"、"SAP SAP S/4HANA"、"SAP SAP LT Replication Server"、"SAP SAP Landscape Management" の 4 種類。
- 5 ファイルにある。

**ライセンスの記述**
- architectures のページに BYOL の記述がある。
- SAP Note 2446441 と 2456953 がライセンスの調整を扱っている。
- `sap-hana-os-support` には BYOS と on-demand の区別、認定表（RHEL 10.0 for SAP など）がある。

### 5.3 認定と版

**版の記述**
- SAP HANA 2.0 SPS 06 と SPS 07 がそれぞれ 10 回出る。
- Agent for SAP は 3.16、3.7、3.3 などの版が出る。
- ABAP SDK は v1.15 と v1.1。

**release notes の終了・非推奨の告知**（`ref-raw/sap__docs__release-notes.md`）

```
Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025.
Version 1 of Google Cloud's Agent for SAP has reached the end of support.
January 11, 2024 Deprecated The Cloud Storage Backint agent for SAP HANA is deprecated, and is replaced by the *Backint* feature of version 3.
Google Cloud's monitoring agent for SAP NetWeaver is deprecated, and is replaced by Google Cloud's Agent for SAP.
... cluster that uses a virtual IP address (VIP) with an alias-IP implementation is deprecated.
```

**ほかの非推奨**
- CVS のサポート終了
- gcpstonith fence agent
- マルチゾーン HA での alias IP の VIP
- RHEL 7.x for SAP
- BigQuery Connector の 2.0 より前の版（January 30, 2023）
- SCP service broker（"DEPRECATED"）

**DM の終了日**
- 1.5 のとおり、ページによって日付が割れている。
- gcp-iac は 2026-04-01 と 2026-03-31 の両方を残している。gcp-sap も原文のまま残し、Notes から gcp-iac に案内する。
- gcp-services-index の Lifecycle 表に載せる候補。

### 5.4 認定マシンタイプの表（iframe）

**iframe のあるページ（3 件）**
- `abap-sdk/code-wizard`、`sap-certifications`、`sap-hana-planning-guide`
- twin にはタグだけが残り、中身は入っていない。

```
<iframe src="https:///frame/sap/docs/sap-hana-planning-guide_44986bb6...frame" class="framebox inherit ...
```

**sap-certifications のデータ**
- JSON で取れる。
  - URL: `https://docs.cloud.google.com/sap/docs/static/sap-certification-widget/sap_certification_data.json`
  - 200、106,588 バイト。`frame/` に保存した。
- 中身は 17 系列（C2〜X5）の 200 マシンタイプ。
  - sap_netweaver 200、sap_hana 67、sap_business_one_on_hana 7
- 社内 google3 のパスを含む LINT コメントが入っているので、それは写さない。
- 扱い方の候補（ユーザーが選ぶ）:
  - (a) JSON から表を作る
  - (b) gcp-compute に案内し、gcp-sap には URL だけ置く
  - (c) 収録しない

**planning guide のストレージ表**
- `sap-hana-planning-guide` のストレージ表も iframe の中にある。
- frame の URL から取れるかどうかは確かめていない。

### 5.5 コードの無いページ

- 133/261 ページに fenced code が無い。
- 「最低 1 つのスニペット」の規則を満たす方法は 2 つで、どちらにするかはユーザーが決める。
  - 担当範囲の中のページから verbatim で借りる。sh のフェンスは 1,643 あり、Agent for SAP のコマンドや HA の crm コマンドがある。
  - gcp-architecture と同じ例外にする。
- 借りる場合、root や S-user が要る例が多い。Codex が安全性を指摘してくると見込んでおく。

## 6. ユーザーの判断が要ること

1. スキルを案 2（推奨）と案 1 のどちらで分けるか。アプリ側の名前。
2. ABAP を言語方針の例外にするか。リファレンスを案 A / B / C のどれで扱うか。
3. Deployment Manager の 14 ページを除くか、縮めるか、収録するか。
4. 規模超過の 9 ページを除くか、統合するか、単独カテゴリの例外にするか。
5. 認定マシンタイプの JSON を 5.4 の (a) / (b) / (c) のどれで扱うか。
6. コードの無い 133 ページで、スニペットを借りるか、例外にするか。
7. 原文の誤記（"SAP SAP ..."、22798102）と、SAP Note リンクの 2 形式をどう扱うか。

## 付録 A. core 261 ページの path → 分類

表は 263 行で、列は path / 製品 / タグ / nav 節 / 行 / 文字。`report-sap.md` に転記するときはこのファイルの中身を貼る。
`<SCRATCH>/gcp-left/sap/table261.md`

---

## 作成したファイル

すべて `<SCRATCH>/gcp-left/sap/` の下にある。

- **スクリプト:** `bin/cats.py`、`bin/prod.py`、`bin/fence.py`、`bin/fetch.sh`、`bin/abapref.py`
- **集計:**
  - 全体と分類: `all.tsv`、`core-prod.tsv`、`cats-core.txt`、`scen.txt`、`table261.md`
  - 重複・コード・ロール: `neardup.txt`、`overlap.txt`、`nofence.txt`、`roles.txt`
  - PR 実績: `prs.json`
  - ABAP SDK: `abapref.tsv`、`abap-classmap.txt`、`gh-tree.json`
  - 取得リスト: `rest-list.txt`、`html-list.txt`
- **取得物:**
  - nav と HTML: `nav/`、`nav1201/`、`html-1201/`
  - twin: `twins-raw/`、`twins/`
  - リファレンスほか: `ref-raw/`（606 件と `_log.tsv`）
  - 認定表: `frame/`（`sap-certifications.frame`、`sap_certification_data.json`）
  - 下見: `idx/`
- **ログとリンク:** `core-twins/`（261 件のシンボリックリンク）、`fetch-ref.out`、`sample5.txt`、`ref-probe.txt`

## 不要になったファイル（削除はしていない）

- `core-twins/`: `core-prod.tsv` から作り直せる。
- `twins-raw/`: `twins/` に整形済みの版がある。
- `html-1201/`、`nav1201/`: 鮮度の確認用で、一致を確認し終えた。
- `idx/`、`ref-probe.txt`、`sample5.txt`、`fetch-ref.out`: 取得前の下見とログ。

計画で使うので残してほしいもの: `ref-raw/`、`frame/`、`abapref.tsv`、`abap-classmap.txt`、`table261.md`、`core-prod.tsv`。
## ユーザー決定（2026-12-01、AskUserQuestion）
1. 分割: 案 2。gcp-sap（基盤: HANA / NetWeaver / 他の DB / HA / Agent for SAP / 運用 / overview / ref arch）と gcp-sap-apps（ABAP SDK ガイド・BigQuery Connector・データ統合・SecOps for SAP）。
2. ABAP SDK: ガイドのみ収録（85 ページ）。クラスリファレンスは docs の URL で案内（案 A）。
3. Deployment Manager の 14 ページ: 手順は除外し、終了告知と Terraform 版への案内を Notes に残す。
4. 規模超過の HA 9 ページ: RHEL / SLES の対を統合し、OS 差は Notes の表へ。コマンドは両 OS 分 verbatim。
既定で進めるもの（質問せず）: 認定マシンタイプは JSON（sap_certification_data.json）から 1 ページの表、コード無しページは担当範囲内から verbatim 借用（借りられなければ統合）、原文の誤記・SAP Note リンク 2 形式は verbatim のまま Notes に Source inconsistency。
