# Azure Phase 0 — part B（2026-12-02）

担当: 計画 `_/local-plans/azure-skills.md` Phase 0 の 10（ライセンス）・5（見積もり）・8（SDK）・9（ツール版 / az）・11〜12（照合・検査スクリプト）と RBAC / REST spec の計測。
パス: `R=<REPO_ROOT>`、`Z=$R/_/tools/azure`、`S=<scratchpad>/azure`。
数値はすべて下記のコマンド出力から引用した。未計測は「未計測」と書く。

## ⚠️ ユーザーゲート（最初に判断が要るもの）

> **2026-12-02 決定済み**（`decisions.md`）: tier 2 は機械生成のみ（ガイドは URL と見出しだけ）、tier 3 は厳しい方の表示で転記（entra-docs は CC BY 4.0 + MIT、
> azurerm docs は MPL-2.0）。この節の分布（378 サービス、entra を tier 1 に数えた版）は part A の確定前の値で、最新は `phase0-summary.md` 2 章
> （376 サービス、entra は tier 3）。見積もりは 10 章（第 2 版）を見ること。

**ライセンスは「一部のみ再配布可」。** 全面 OK でも全面 NG でもない。

- Learn の Terms of Use（既定）は "personal and non-commercial use" のみで、改変・再配布を禁止する。ただし同ページに
  "Certain documentation may be subject to explicit license terms separate from the terms contained here. To the extent the terms conflict, the explicit license terms control." とある。
- 明示ライセンスがあるのは **公開ミラーがある原本リポジトリ**（CC-BY-4.0 + コードは MIT）と、MIT の spec / CLI / SDK リポジトリ。
- 次の原本リポジトリは **公開ミラーが見つからない**（MicrosoftDocs の公開リポジトリ 688 件の一覧に該当名なし、`gh api` で 404、2026-12-02）。
  ここから来る Learn ページには明示ライセンスが見当たらず、TOU の既定条項だけが残る → **現時点の根拠では転記不可（tier 2）**。

| 原本（`original_content_git_url`） | 標本ページの領域 | 影響するスキル（計画名） |
| --- | --- | --- |
| `azure-aks-docs-pr` | AKS | `azure-aks` |
| `azure-ai-docs-pr` | Foundry / Azure OpenAI / AI Search / Machine Learning | `azure-foundry-models` / `azure-foundry-agents` / `azure-ai-search-services` |
| `nosql-docs-pr` | Cosmos DB | `azure-cosmos-db-nosql` |
| `azure-security-docs-pr` | Key Vault | `azure-key-vault-security` |
| `azure-databases-docs-pr` | PostgreSQL（MySQL も同系と推定・未計測） | `azure-sql-relational` の一部 |
| `azure-management-docs-pr` | Container Registry | `azure-container-apps-acr` の一部 |
| `defender-docs-pr` | Defender for Cloud | `azure-key-vault-security` / `azure-governance-cost` の一部 |
| `architecture-center-pr` | Architecture Center | `azure-architecture` |
| `azure-docs-rest-apis` | REST リファレンス（描画済み） | REST は MIT の `azure-rest-api-specs` から生成すれば回避可 |

- 全サービスでの分布（part A の `services.tsv` 378 サービスの license_tier 列、本 part の tier 判定を適用したもの）:
  `1:CC-BY-4.0:azure-docs` 172 / `2:no-public-mirror` 112 / 空欄 40 / `1:MIT:entra-docs` 21 / azure-dev-docs 7 / azure-compute-docs 6 / sql-docs 5 /
  azure-stack-docs 5 / azure-monitor-docs 4 / その他 tier 1 各 1（dataexplorer-docs・fabric-docs・visualstudio-docs・windows-iotcore-docs・azure-docs-cli・
  cloud-adoption-framework）。対象内スキルのうち tier 1 のサービスが 0 件のもの: azure-ai-search-services 0/10、azure-cosmos-db-nosql 0/3、
  azure-machine-learning 0/3、azure-foundry-models 0/1、azure-redis 0/1、azure-databricks 0/1（`$Z/estimate.txt` 先頭行）。
- 判断が要るもの（tier 3）: `entra-docs`（LICENSE ファイルは MIT、README / ThirdPartyNotices は CC-BY-4.0 + MIT と記載し食い違う）、
  `hashicorp/terraform-provider-azurerm`（MPL-2.0、ファイル単位のコピーレフト。`azure-terraform` に影響）。
- tier 2 の選択肢（ユーザー判断）: (a) 該当スキルは REST（spec, MIT）・`az`（azure-cli, MIT）・RBAC（azure-docs, CC-BY）・SDK（MIT）の
  機械生成部分だけで作り、手書きガイドは書かない／公式 URL への導線と事実の要約（自作の文章）に留める、(b) Microsoft に許諾を確認する、
  (c) 該当スキルを保留。見積もり（6 章）は (a) を縮退案として併記した。

## 1. ライセンス（計画 0-10）

### 1.1 取得したもの

写しは `$Z/lic/`（ファイル名 `<owner>__<repo>__<sha10>__<file>`）、取得ログ `$Z/lic/_fetch_log.txt`。取得日はすべて 2026-12-02。

コマンド（リポジトリのメタデータ）:

```text
$ gh api repos/<r> --jq '[.visibility, (.license.spdx_id // "none"), .default_branch, .archived, .pushed_at] | @tsv'
MicrosoftDocs/azure-docs	public	CC-BY-4.0	main	false	2026-12-01T15:20:15Z
MicrosoftDocs/azure-docs-cli	public	CC-BY-4.0	main	false	2026-12-01T12:46:36Z
MicrosoftDocs/azure-docs-sdk-python	public	CC-BY-4.0	main	false	2026-12-01T15:49:25Z
MicrosoftDocs/azure-docs-sdk-node	public	CC-BY-4.0	main	false	2026-12-01T15:50:11Z
MicrosoftDocs/entra-docs	public	MIT	main	false	2026-12-01T08:36:26Z
MicrosoftDocs/sql-docs	public	CC-BY-4.0	live	false	2026-11-30T23:39:27Z
MicrosoftDocs/azure-compute-docs	public	CC-BY-4.0	main	false	2026-11-30T23:05:41Z
MicrosoftDocs/azure-dev-docs	public	CC-BY-4.0	main	false	2026-12-01T00:06:30Z
Azure/azure-rest-api-specs	public	MIT	main	false	2026-12-01T15:48:40Z
Azure/azure-cli	public	MIT	dev	false	2026-12-01T13:27:45Z
Azure/azure-cli-extensions	public	MIT	main	false	2026-11-27T07:45:40Z
Azure/azure-sdk-for-js	public	MIT	main	false	2026-12-01T10:06:05Z
Azure/azure-sdk-for-python	public	MIT	main	false	2026-12-01T13:20:22Z
Azure/azure-sdk-for-rust	public	MIT	main	false	2026-12-01T07:30:55Z
Azure/bicep	public	MIT	main	false	2026-12-01T09:23:46Z
Azure/azure-dev	public	MIT	main	false	2026-12-01T14:02:47Z
hashicorp/terraform-provider-azurerm	public	MPL-2.0	main	false	2026-12-01T14:59:24Z
MicrosoftDocs/azure-aks-docs	... "status":"404"
MicrosoftDocs/azure-ai-docs	... "status":"404"
MicrosoftDocs/azure-databases-docs	... "status":"404"
MicrosoftDocs/azure-management-docs	... "status":"404"
$ gh api repos/MicrosoftDocs/azure-monitor-docs ...
azure-monitor-docs	public	CC-BY-4.0	main	false	2026-11-30T18:12:07Z
```

公開リポジトリの全件一覧（`$Z/data/microsoftdocs_public_repos.tsv`）:

```text
$ gh api 'orgs/MicrosoftDocs/repos?type=public&per_page=100' --paginate --jq '.[] | [.name, (.license.spdx_id // "none"), .archived, .pushed_at] | @tsv' > $Z/data/microsoftdocs_public_repos.tsv; wc -l
     688
azure-aks-docs / azure-ai-docs / nosql-docs / azure-security-docs / azure-databases-docs / azure-management-docs /
defender-docs / architecture-center / azure-docs-rest-apis → 一覧に該当行なし（空）
```

### 1.2 引用（verbatim）

- MicrosoftDocs/azure-docs `ThirdPartyNotices.md`（`4609470fe7`、https://github.com/MicrosoftDocs/azure-docs/blob/4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0/ThirdPartyNotices.md）:
  "Microsoft and any contributors grant you a license to the Microsoft documentation and other content
  in this repository under the [Creative Commons Attribution 4.0 International Public License](https://creativecommons.org/licenses/by/4.0/legalcode),
  see the [LICENSE](LICENSE) file, and grant you a license to any code in the repository under the [MIT License](https://opensource.org/licenses/MIT). See the
  [LICENSE-CODE](LICENSE-CODE) file."
  同 "The licenses for this project do not grant you rights to use any Microsoft names, logos, or trademarks."
  `LICENSE` 先頭行 "Attribution 4.0 International"、`LICENSE-CODE` 先頭 "The MIT License (MIT) / Copyright (c) Microsoft Corporation"。
- 同じ Legal Notices 文は `azure-docs-cli`・`sql-docs`・`azure-compute-docs`・`azure-dev-docs`・`azure-monitor-docs`・
  `azure-docs-sdk-python`・`azure-docs-sdk-node` の ThirdPartyNotices にもある（`grep -n 'license to'` で各 2 行目にヒット）。
  `LICENSE-CODE` は azure-docs と azure-docs-cli でバイト一致（`cmp` → same-code-lic）。
- MicrosoftDocs/entra-docs（`b176702474`）: `LICENSE` は "MIT License / Copyright (c) Microsoft Corporation."。一方 `README.md` 78 行目と
  `ThirdPartyNotices.md` は "grant you a license to the Microsoft documentation and other content in this repository under the [Creative Commons Attribution 4.0 International Public License] ... and grant you a license to any code in the repository under the [MIT License]"。**食い違い（tier 3）**。
- Microsoft Learn Terms of Use（https://learn.microsoft.com/en-us/legal/termsofuse 、`updated_at` 2025-05-12、`git_commit_id` 9fd90ed833034800434458aef187ba08d8dc9d5b、
  写し `$Z/lic/learn.microsoft.com_en-us_legal_termsofuse.html` / テキスト `learn-termsofuse.txt`）:
  - "Unless otherwise specified, the Services are for your personal and non-commercial use. You may not modify, copy, distribute, transmit, publicly display, perform, reproduce, publish, license, create derivative works from, transfer or sell any information, software, products or services obtained from the Services (except for your own, personal, non-commercial use) without prior written consent from Microsoft."
  - "Certain documentation may be subject to explicit license terms separate from the terms contained here. To the extent the terms conflict, the explicit license terms control."
- Microsoft.com Terms of Use（https://www.microsoft.com/en-us/legal/terms-of-use 、"Last Updated: February 7, 2022"、写し `$Z/lic/www.microsoft.com_en-us_legal_terms-of-use.html` / `ms-termsofuse.txt`）:
  "(2) unless explicitly covered by another license or agreement, use of such Documents from the Services is for informational and non-commercial or personal use only ..."
- `Azure/azure-rest-api-specs` LICENSE（`c350237999`）: "The MIT License (MIT) / Copyright (c) 2017 Microsoft"。
  `Azure/azure-cli`（`370df9e90a`）・`azure-cli-extensions`（`3ae4566e41`）・`azure-sdk-for-js`（`d41ccb1ac9`）・`azure-sdk-for-python`（`fa4e5c42cc`）・
  `azure-sdk-for-rust`（`5923a27c11`、`LICENSE.txt`）・`bicep`（`312cdba714`）・`azure-dev`（`8feb205303`）は MIT。
- `hashicorp/terraform-provider-azurerm`（`90164284f6`）: MPL-2.0（`LICENSE` 16,761 bytes）。

### 1.3 Learn ページ → 原本リポジトリの対応（標本 36 URL）

`$Z/data/lic_sample_pages_meta.txt`（各ページの `original_content_git_url` / `gitcommit`）→ `$Z/tools/doc_sources.py` → `$Z/data/doc_sources.tsv`。

```text
$ python3 -I $Z/tools/doc_sources.py $Z/data/lic_sample_pages_meta.txt $Z/data/microsoftdocs_public_repos.tsv > $Z/data/doc_sources.tsv
$ awk -F'\t' 'NR>1{print $6}' doc_sources.tsv | sort | uniq -c
   1 -      ← azure/developer/javascript/sdk/azure-sdk-overview が 404
  21 1
  13 2
   1 3      ← entra
```

公開ミラーの SHA は Learn の `git_commit_id` と一致する（9/9 件が公開リポジトリで解決）:

```text
$ gh api repos/MicrosoftDocs/<repo>/commits/<git_commit_id> --jq '.commit.committer.date'
azure-docs 104fda28f3 2026-05-15T21:54:03Z     (storage-blobs-introduction)
azure-docs 9298d458ee 2026-09-21T19:43:30Z     (functions-overview)
azure-docs ab64805cf6 2026-11-26T00:34:08Z     (rbac permissions/compute)
azure-compute-docs 095e868b03 2026-11-05T10:03:43Z
azure-monitor-docs 1c61fc0984 2026-10-09T18:27:28Z
azure-dev-docs ffc3b47ce1 2026-10-16T18:54:33Z
sql-docs b9060f3c5c 2026-10-21T14:12:46Z
entra-docs ad2392b54e 2026-06-15T16:35:27Z
azure-docs-cli 4150b72060 2026-11-16T01:10:45Z
```

公開 `azure-docs` の `articles/` 直下は 148 ディレクトリで、`aks` / `cosmos-db` / `key-vault` / `postgresql` / `mysql` / `container-registry` /
`search` / `ai-foundry` / `ai-services` / `machine-learning` / `architecture` / `defender-for-cloud` / `virtual-machines` / `azure-monitor` は 0、
`storage` / `azure-functions` / `app-service` / `container-apps` / `role-based-access-control` / `azure-resource-manager` / `api-management` /
`service-bus-messaging` / `governance` / `static-web-apps` / `event-grid` / `virtual-network` / `data-factory` / `logic-apps` は 1
（VM は azure-compute-docs、Monitor は azure-monitor-docs にある）。

### 1.4 AWS の決定との比較と提案

| 項目 | AWS（0-6、2026-12-01 決定） | Azure（提案） |
| --- | --- | --- |
| 文書 | CC-BY-SA-4.0（Site Terms 一括） | **CC-BY-4.0**（公開ミラーのある原本のみ。ShareAlike なし） |
| コード | MIT-0 | **MIT**（著作権表示と許諾文の同梱が必要。MIT-0 と違う） |
| 機械生成の元 | api-models-aws Apache-2.0 | azure-rest-api-specs MIT / azure-cli MIT / SDK MIT |
| 範囲外 | なし | tier 2（公開ミラーなし）は明示ライセンスなし |

提案:

1. 各 azure-* スキルに `LICENSE.md`（AWS の `LICENSE.draft.md` と同型）を置く。節は (1) Microsoft documentation text: CC BY 4.0
   （帰属 "Microsoft Corporation and contributors, Microsoft Learn documentation"、ライセンス URL、改変の明示: 抜粋・再構成・短縮・Markdown 化・Adapted、
   Microsoft による推奨・保証の表明でない旨（no endorsement）、商標は許諾外）、(2) code from the documentation: MIT（`LICENSE-CODE` の全文を同梱）、(3) 機械生成の元（azure-rest-api-specs /
   azure-cli / SDK の MIT 全文と SHA）。SKILL.md には出典・ライセンス・改変した旨を 1 節で置く。frontmatter は 3 キーのまま。
2. **取得方式の変更（計画の 0-1 に影響）**: tier 1 の本文は描画済み Learn ページではなく、**公開ミラーの Markdown を Learn の `git_commit_id` で pin して取得**する。
   ライセンスの根拠（そのリポジトリの LICENSE）と出典 SHA が一致し、外部から開ける pin になる（計画は `git_commit_id` を「外部から開けない」としていたが、
   公開ミラーでは開ける）。part A の twin 取得方式と突き合わせが要る。
3. REST / `az` / RBAC のページは MIT（spec / azure-cli）と CC-BY（azure-docs の RBAC ページ）の原本からのみ生成する。描画済みの REST リファレンス
   （`azure-docs-rest-apis`、公開ミラーなし）は使わない。
4. `check_skills.py` に LICENSE.md の存在と、`source:` の原本リポジトリが tier 1 であることの検査を入れる（7 章。`--tiers` 入力）。
5. tier 2 / 3 はユーザー判断（冒頭のゲート）。

残置ファイル（削除禁止のため残した）: 最初のループの失敗で `$Z/lic/` に 0 バイト・改行入りの名前のファイルが 14 件できた
（`ls $Z/lic` で `...__LICENSE\nLICENSE-CODE\n...` の形のもの）。不要。

## 2. REST spec（`Azure/azure-rest-api-specs`）

- pin: `main` の `c3502379990ac2bf75ebc51f71327a817efa3f39`（2026-12-01T09:58:38-05:00）。`git clone --depth 1 --filter=blob:none --sparse` で
  `specification/**/{resource-manager,data-plane}/**/*.json` と `readme.md` だけを `$S/specs` に取得。
- **現行のリリースタグは無い**（`git ls-remote --tags` は `archive/lastOriginalFormat` / `azurerm-dns-2016-04-01` / `azurestack-2.1.1-release` / `v1.4` の 4 本のみ）→ SHA pin。
  各 operation の版は api-version で示す。
- スクリプト: `$Z/tools/rest_inventory.py`（棚卸し）、`$Z/tools/rest_measure.py`（ページ規模の原数）。

```text
$ python3 -I $Z/tools/rest_inventory.py $S/specs/specification $Z/data/rest_providers.tsv $Z/data/rest_ops.tsv
swagger_files=16222 unparsable_json=0 readmes=693 {'readme_units': 583, 'fallback_units': 5, 'missing_input': 11}
units=588 providers=468 rm_providers=306 ops_stable=18126 (rm 15120 / dp 3006) preview_only=5199 (rm 3659 / dp 1540) dropped_old=4511 definitions=38630 kept_ops_rows=23325
$ cut -f3 rest_ops.tsv | sort | uniq -c
4866 preview-only
18126 stable
 333 stable-in-preview-tag
```

- `rest_providers.tsv`（588 行 = spec unit。列: provider, plane, spec_path, rule, stable_tag_or_version, latest_stable_api_version,
  n_ops_stable, preview_tag_or_version, n_preview_only, n_dropped_old, n_definitions, n_swagger_files）。resource-manager 421 unit、data-plane 167 unit
  （data-plane: stable 3,006 + preview-only 1,540）。stable 版の無い（preview のみの）unit は 160、その preview-only operation は 3,076。
- `rest_ops.tsv`（23,325 行 = 収録対象 operation。kind = stable / preview-only / stable-in-preview-tag、method、path、swagger ファイル）。check_coverage.py の入力。
  `stable-in-preview-tag`（333）は preview tag が stable のファイルも含み、そのファイルにだけある operation（stable tag より新しい stable 版）。
- **operationId は unit 間で重複する**（`cut -f4 rest_ops.tsv | sort | uniq -d | wc -l` → 1524 種。同一スキル内でも `Operations_List` 等が重複）。
  そのため照合は (spec_path, operationId) 単位（7 章）。生成ページは unit ごとに分け、`source:` に spec の GitHub URL（SHA 付き）を置く前提。
- **修正履歴（重要、part A へ）**: 初版の readme 解析は `suppressions:` の `from: - x.json` まで input-file に数えて tag を無効にしていた
  （DeviceRegistry の既定 tag `package-2026-11` が落ち、2024-11 が選ばれた）。修正後に unit のパスが 2 件変わった:
  `discovery/resource-manager/Microsoft.Discovery` → `discovery/resource-manager`、`ai/data-plane/OpenAIAssistants/OpenApiV2` → `ai/data-plane/OpenAIAssistants`。
  part A の `assign_providers.tsv` は旧パスのままのため、`make_assign_b.py` が前方一致で引いている（basis `a-prefix`）。A 側で張り直しが要る。
- operation の多い provider（stable + preview-only）: Microsoft.Network 987 / Microsoft.Web 731 / Microsoft.ApiManagement 697 / awsconnector 671 /
  Microsoft.Sql 660 / Microsoft.Migrate 423 / Microsoft.Compute 368 / Microsoft.DocumentDB 343。

### 2.1 旧版を operationId で落とす規則（提案）

**readme 規則を採用する**: 各 unit の `readme.md` の tag（`yaml $(tag) == '<tag>'` の `input-file:`）を読み、

1. stable tag = input-file がすべて `stable/` の tag のうち、既定 `tag:` が stable ならそれ、無ければ最大 api-version を含む tag。その全 operationId を収録。
2. preview tag = `preview/` を含む tag のうち最大 api-version が stable tag より新しいもの（既定 tag 優先）。stable tag に無い operationId だけを preview-only として収録。
3. それ以外（旧 stable / 旧 preview にだけある operationId）は落とす（dropped_old 4,511）。readme の tag が読めない 5 unit はディレクトリ規則で代替。

落とした operation の中身（大きい unit の抜き取り、最後に現れた版の分布）: Microsoft.Web 368（2015-08-01 が 295）、CostManagement 109（2018-08-01-preview 53・
2019-03-01-preview 34）、ApiManagement 167（2016-10-10 が 101）、data-plane Batch 88（`2024-07-01.20.0` が 77。TypeSpec 移行で operationId が改名され、
新名は収録側にある）。大文字小文字だけの差は 0 件。旧版の削除・改名で、取りこぼしではないと判断した（全件の目視はしていない）。

理由（実測）: Compute は 1 unit に版系列が複数あり（既定 `package-2026-04-01` の input-file は `stable/2026-04-01/ComputeRP.json`・
`stable/2026-03-02/DiskRP.json`・`stable/2021-07-01/skus.json`・`stable/2025-12-03/GalleryRP.json`）、ディレクトリの最大版だけを取る規則では
206 operation（dropped 107）、readme 規則では 310 operation（dropped 33）。参考: 初回のディレクトリ規則の全体値は
`ops_stable=17786 preview_only_A=4401 B=4900 C=7098 dropped_old=2861`（A = 最新 preview のみ、B = stable より新しい全 preview の和、C = 一度も stable に無い）。

## 3. az CLI とツール版（計画 0-9）

| ツール | 版（タグ） | commit | 日付 | 出典 |
| --- | --- | --- | --- | --- |
| az CLI | `azure-cli-2.94.0` | `eb893a4d4bcc98cd156e451234bc7ffe3bf4bd84` | release 2026-11-30T23:33:41Z | `gh api repos/Azure/azure-cli/releases`、PyPI `azure-cli` 2.94.0 |
| Bicep | `v0.49.2` | `b34271ac51d820e7d448555fe7a6c1dbdb9e82c8` | release 2026-11-06T19:41:01Z | `gh api repos/Azure/bicep/releases` |
| azd | `azure-dev-cli_1.40.0` | `f4b6582b40342f6e546442db8003bb3e7142da81` | release 2026-11-25T21:31:27Z | `gh api repos/Azure/azure-dev/releases` |
| Terraform azurerm | `v5.15.0` | `78bd7e69c273b4017d85e135a61445218ea1935c` | release 2026-11-24T00:29:13Z | `gh api repos/hashicorp/terraform-provider-azurerm/releases` |

計画の観測値（az 2.92.0 / azd 1.37.3 / azurerm v5.14.0）から az・azd・azurerm が更新されている。Bicep は v0.49.2 のまま。表は `$Z/data/tool_versions.tsv`。

### 3.1 az コマンドの列挙

出典は 2 つで突き合わせた。

1. **MicrosoftDocs/azure-docs-cli**（CC-BY-4.0、`e3f9c4ae51ac3f475479deb861b387b115ef43ae`、2026-12-01T12:46:29Z）の
   `docs-ref-autogen/Latest-version/latest/**.yml`（コア + 拡張。各コマンドに `status` / `sourceType` / 拡張名がある）。
2. **azure-cli 2.94.0 を `$S/azvenv` に pip install** し、`HOME` / `AZURE_CONFIG_DIR` / `AZURE_EXTENSION_DIR` を `$S` に向けて、
   コマンド表をオフラインで読み出した（`$Z/tools/az_dump.py`。ログイン・Azure API 呼び出しなし）。
   注: az は起動時に PyPI へ版確認を 1 回行い `$S/azconfig/versionCheck.json` に書いた（`"pypi": "2.94.0"`）。Azure API ではない。
   `$S/azconfig` にはほかに `extensionIndex.json`（`{"version": "2.94.0", "cloudProfile": "latest", "commandIndex": {}}`）・`commandIndex.json`・
   `azureProfile.json`（`{}`）・`config`（`[cloud] name = AzureCloud`）ができた。いずれも az のローカルキャッシュで、資格情報・サブスクリプションは無い。
   実行前後で `~/.azure` は存在しない（`ls: <HOME>/.azure: No such file or directory`）。`$S` 外の新規ファイルは無関係の
   `~/.codex/logs_2.sqlite-wal` のみ（`find ~ -maxdepth 2 -newer $S/az_marker -not -path '*/Library/*'`）。

```text
$ python3 -I $Z/tools/az_inventory.py $S/docscli/docs-ref-autogen/Latest-version/latest $Z/data/az_groups.tsv $Z/data/az_commands.tsv $Z/data/az_core_commands.tsv
yaml_fallback_files=0
yml_files=3562 command_names=14325 entries=14730 core=6238 extension=8475 both=388 ext_only=8087 top_groups=290 core_groups=101 extension_only_groups=189 extensions=214 preview=2389 experimental=520 deprecated=339
core_dump=6271 docs_core=6238 in_dump_not_docs=96 in_docs_not_dump=63
$ awk -F'\t' 'NR>1{p+=$6;e+=$7;n++} END{print n" entries params "p" examples "e}' az_commands.tsv
14730 entries params 125634 examples 18151
$ env HOME=$S/azhome AZURE_CONFIG_DIR=$S/azconfig AZURE_EXTENSION_DIR=$S/azext $S/azvenv/bin/python -I $Z/tools/az_dump.py $Z/data/az_core_commands.tsv
commands=6271 groups=102 preview=298 experimental=5 deprecated=68 params=66346
```

| 数え方 | コマンド数 | トップレベルグループ |
| --- | --- | --- |
| コアのみ（docs） | 6,238 | 101 |
| コアのみ（venv の 2.94.0 コマンド表） | 6,271 | 102 |
| コア + 拡張（docs、名前で重複除去） | 14,325（拡張のみ 8,087、両方 388） | 290（拡張のみ 189）、拡張 214 個 |

- docs と venv の差: venv にだけある 96 件は GA 58 / deprecated 37 / preview+deprecated 1（`batchai` 30・`cosmosdb` 15・`iot` 11・`group` 10・`deployment` 10 等、
  docs が載せない非表示・非推奨コマンド）、docs にだけある 63 件はすべて `spring connection *`。**照合の正は docs 側を提案**（公開出典・CC-BY・
  拡張も同じ形式で取れる）。venv のコマンド表は「docs に無い非表示コマンド」の検出に使う。
- `az_groups.tsv`（290 行。列 group, n_commands, n_core, n_extension, n_preview, n_experimental, n_deprecated, source, extensions）。
  大きいグループ: network 1,447（コア 957）/ iot 830 / monitor 361 / storage 328 / containerapp 313 / cosmosdb 306 / sql 300 / ml 279（拡張のみ）/ spring 260（全件 deprecated）/ aks 257。
- 計画は拡張の扱いを明記していない（「担当コマンドグループの全コマンド・全フラグ」）。見積もりは両方で出した（6 章 c 案）。

## 4. SDK（計画 0-8）

```text
$ python3 -I $Z/tools/sdk_inventory.py $S/sdk-js $S/sdk-python.files $S/sdk-rust $S/cratesio $S $Z/data/sdk_packages.tsv
js: dirs=484 excluded=28 mgmt=308 (GA 235) data=148 (GA 90, preview 54, pre-1.0 0, unreleased/unpublished 4)
python: dirs=452 excluded=0 mgmt=300 (GA 235) data=152 (GA 105, preview 39, pre-1.0 0, unreleased/unpublished 8)
rust: dirs=36 excluded=15 mgmt=1 (GA 0) data=20 (GA 18, preview 0, pre-1.0 2, unreleased/unpublished 0)
```

| リポジトリ | HEAD（2026-12-01 取得） | タグの形 | タグ数 |
| --- | --- | --- | --- |
| Azure/azure-sdk-for-js | `d41ccb1ac9c4783983efb1f8931976c7efe0d06b` | `@azure/<pkg>_<ver>`（例 `@azure/storage-blob_12.34.0`） | 5,021 |
| Azure/azure-sdk-for-python | `fa4e5c42cc1458b2aaa6652be9b7b222d8f1ba50` | `<pkg>_<ver>`（例 `azure-storage-blob_12.32.0`） | 5,645 |
| Azure/azure-sdk-for-rust | `5923a27c1102c31b24aa20c147415ec8ef3cfca1` | `<crate>@<ver>`（例 `azure_storage_blob@1.1.0`） | 728 |

- リポジトリ全体のリリースタグは無く、**パッケージ単位のタグ**。pin は「パッケージごとの最新 stable タグ」（`sdk_packages.tsv` の latest_stable 列）。
  例: JS `@azure/identity` 4.14.1 / `@azure/storage-blob` 12.34.0 / `@azure/core-rest-pipeline` 1.25.1、Python `azure-identity` 1.27.0 / `azure-storage-blob` 12.32.0 / `azure-core` 1.41.0。
- JS の除外 28 = `private: true` 24 + `@azure-tools/test-*` 4（初版は `test` の部分一致で attestation / loadtesting / devtestlabs を誤って除外していたため修正）。
- mgmt / data の判定は名前（JS `@azure/arm-*`、Python `azure-mgmt-*`、Rust `azure_resourcemanager_*`）。Python の版はブロブを取得していないため未計測（タグからのみ）。
- **Rust の成熟度**（crates.io API、2026-12-02）: GA（max_stable ≥ 1.0）= `azure_core` 1.1.0 / `azure_identity` 1.0.0 / `azure_storage_blob` 1.1.0 /
  `azure_storage_queue` 1.1.0 / `azure_data_cosmos` 1.0.0 / `azure_security_keyvault_{secrets,keys,certificates}` 1.0.1 / `azure_core_amqp` 1.1.0 /
  `typespec*` 等 18 crate。pre-1.0 = `azure_messaging_eventhubs` 0.16.0 / `azure_messaging_eventhubs_checkpointstore_blob` 0.9.0、
  mgmt は `azure_resourcemanager_keyvault` 0.1.0 のみ。`azure_messaging_servicebus` は `publish = false`（未公開、repo 版 0.22.0）。
  docs.rs は版付き URL で取得可（`https://docs.rs/azure_storage_blob/1.1.0/azure_storage_blob/` → 200、`azure_identity/1.0.0` → 200、
  `azure_messaging_eventhubs/0.16.0` → 200、`docs.rs/crate/azure_core/1.1.0/source/` → 200）。
- 提案（分割と pin）:
  - `azure-sdk-js` / `azure-sdk-python` / `azure-sdk-rust` の 3 スキルは共通パターン（Identity・クライアント構築・retry / pagination / LRO・
    パッケージ命名）と **パッケージ一覧表**（`sdk_packages.tsv` から生成: パッケージ名・mgmt/data・最新 stable・状態）を担当。
    pin は core 系パッケージ（JS `@azure/core-*` + `@azure/identity`、Python `azure-core` + `azure-identity`、Rust `azure_core` + `azure_identity`）
    の stable タグ。サービス固有の例は各サービススキルの samples（計画どおり）で、そのパッケージの stable タグを Notes に書く。
  - Rust は Event Hubs（0.x）・Service Bus（未公開）・mgmt（keyvault 0.1.0 のみ）を Notes に明記。Rust で書けないサービス（mgmt 全般・
    Service Bus 等）は samples を「Rust SDK なし（2026-12-02 時点）」と明記し REST 呼び出しの例は作らない（捏造防止）。

## 5. RBAC

- 出典: Learn の "Azure built-in roles" と "Azure resource provider operations" の原本 = 公開 **MicrosoftDocs/azure-docs**（CC-BY-4.0）の
  `articles/role-based-access-control/`（`built-in-roles.md` 索引 + `built-in-roles/<category>.md` 19 ファイル、`permissions/<category>.md` 18 ファイル）、
  `4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0`（2026-12-01T09:20:14-06:00）。ログイン不要。tier 1。
- **`az role definition list` / `az provider operation list` はログインが要るため使わない**（照合の正は上記ページ）。

```text
$ python3 -I $Z/tools/rbac_inventory.py $S/azdocs/articles/role-based-access-control $Z/data/rbac_roles.tsv $Z/data/rbac_ops_by_provider.tsv $Z/data/rbac_ops.tsv
roles_index_rows=506 role_sections=507 roles_with_json=507 unique_role_ids=507 providers=153 provider_sections=170 actions=14634 data_actions=4032 unique_operations=18074
```

- 組み込みロール 507（各ロール節の JSON の GUID が一意 507）。索引 `built-in-roles.md` の GUID は 505 で、節にだけある 3 件
  （`eed3b665-…` / `142bfaed-…` / `de754d53-…`）と索引にだけある 1 件（`56be40e2-…`）がある（原文の不整合。照合はロール節を正とする）。
- provider operations: provider 152（152 節）、Action 14,634 + DataAction 4,032、一意 18,074。初版の「provider 153・170 節」は各 permissions ページ末尾の
  `## Next steps` 18 節を provider に数えた誤り（10.2 で修正。part A の指摘）。
- 出力: `rbac_roles.tsv`（role, id, category, 権限数 4 種, providers）、`rbac_ops_by_provider.tsv`（provider, category, azure_service, n_actions, n_data_actions）、`rbac_ops.tsv`（全 operation）。

## 6. 見積もり（計画 0-5）— 第 1 版（**10 章の第 2 版で置き換え**。式の仮定と暫定割り当てによる）

- スクリプト `$Z/tools/estimate.py`、出力 `$Z/estimate.txt`（part A の `assign_providers.tsv` で REST を割り当て）と
  `$Z/estimate_provisional.txt`（27 スキルへの名前規則の仮割り当て）。
- 割り当て: `$Z/tools/make_assign_b.py` → `$Z/data/assign_b.tsv`（kind, id, skill, basis）。REST 588 unit は part A（`a`）、RBAC provider 153 は
  part A の provider → skill の最頻値（143）か仮規則（10）、az 290 グループは仮規則（part A は az を割り当てていない）。
  `check_coverage.py assign` の結果: `ids 1031 orphans 106 [az のみ] duplicates 0 extra 0`。
  part A は計画外のスキル 14 件（azure-machine-learning / azure-migrate-transfer / azure-native-isv / azure-backup-recovery 等）を提案しており、
  合計 41 スキルで見積もった。**az の仮規則は計画の 27 名しか知らないため、新スキルの az 行数は 0 になっている**（例: `ml` は azure-foundry-models に入る）。
- 行数の式（**定数は仮定**。生成ページの試作は未実施で、GCP の生成ページの実測値と比べて桁が合うことだけを確かめた）:

```text
$ find gcp-*/references/rest -name '*.md' ! -name README.md -exec cat {} + | wc -l      → 179542   （### `method` 見出し 17134 → 10.5 行/method）
$ find gcp-*/references/rest-schemas -name '*.md' ! -name README.md -exec cat {} + | wc -l → 349360   （### 型 40256 → 8.7 行/型）
$ python3 -I $Z/tools/rest_measure.py $S/specs/specification $Z/data/rest_ops.tsv $Z/data/rest_measure.tsv
units 584 ops=23325 preview_only=4866 params=109792 responses=54243 ops_with_example=22174 example_lines=1471998 example_missing=0 defs=49084 props=181742
```

  REST operation = 9 + パラメーター数（平均 13.7 行。GCP 実測 10.5 行/method）、型 = 6 + プロパティ数（平均 9.7 行。GCP 実測 8.7 行/型）、
  例 = 先頭 `x-ms-examples` の JSON 行数（実測、`rest_measure.py`）+ 3、az コマンド = 12 + 2 × パラメーター数 + 5 × 例（平均 35.2 行。GCP の gcloud ページは
  892,172 行 / 16,616 コマンド = 53.7 行で、help 全文を載せる形式）、RBAC ロール = 10 + 権限数、RBAC operation = 1 行 + provider 節 6 行（仮定）、
  手書きガイド = GCP の手書き行数のスキル中央値 15,012 行（AWS 見積もりと同じ仮定。GCP の手書きページは 5,150 ページ / 665,397 行）。
  part A の `services.tsv` の toc_local_pages で上限を出すことも試したが、共有 TOC の重複が大きく（例: azure-bicep-arm 45,006 ページ、azure-services-index 26,786 ページ）
  今回は使っていない。
  PR は brief の **1,500 行 / 340KB**（60.2 B/行）と、GCP 実績の平均 PR（手書き 3,192 / 機械生成 3,002 行）の 2 通り。ラウンドは GCP 中央値（手書き 4 / 機械生成 2）と 2 / 5、
  期間は GCP 実績 119.6 rounds/day（`$R/_/tools/aws/estimate.txt` の値）。

`$Z/estimate.txt` より（41 スキル）:

| 案 | 総行数 | PR @1.5k | PR @GCP 平均 | ラウンド（中央値, GCP 平均 PR） | 期間（日, 119.6 rounds/day、2〜5 ラウンド/PR） |
| --- | --- | --- | --- | --- | --- |
| a: 全部（ガイド + REST の表・型・operation ごとに例 1 件 + az コア・拡張 + RBAC） | 2,709,797 | 1,807 | 890 | 2,167 | 18.1（14.9〜37.2） |
| b: a から REST の例を除く | 1,608,987 | 1,073 | 524 | 1,433 | 12.0（8.8〜21.9） |
| c: b で az はコアのみ | 1,454,473 | 970 | 472 | 1,330 | 11.1（7.9〜19.7） |
| d: 縮退（REST は operation 表のみ・az は構文 + フラグ表のみ・RBAC はロール一覧 + operation） | 1,117,846 | 745 | 360 | 1,106 | 9.2（6.0〜15.1） |
| e: b で手書きガイドを tier 1 のサービス比率で縮小（tier 2 は転記しない） | 1,455,846 | 971 | 476 | 1,241 | 10.4（8.0〜19.9） |

（@1.5k の期間: a 37.1 / b 24.8 / c 23.1 / d 19.3 / e 21.4 日。e のサービス比率は part A の `services.tsv` の license_tier と `assign.tsv`。
例: azure-ai-search-services 0/10、azure-cosmos-db-nosql 0/3、azure-aks 1/4、azure-key-vault-security 6/11、azure-machine-learning 0/3、azure-foundry-models 0/1）

- 内訳（全体）: 手書きガイド 615,492、REST operation 240,473 / 型 355,347 / 例 1,100,810、az コア 217,949 / 拡張 154,514、RBAC 25,212。
  **REST の例（operation ごと 1 件）だけで 110 万行**あり、a 案は AWS の 358〜480 PR を大きく超える。
- 縮退案の提案: (1) REST の例は operation ごとに入れず、リソース単位で代表 1 件（または例のファイルへの GitHub リンクを Notes に置く）、
  (2) az 拡張は「コアと同名グループを拡張するもの」だけにする、(3) d 案（表のみ）。b〜c 案（GCP 平均 PR で 472〜523 PR）が AWS の範囲に近い。
- 注意（過小・過大）: 手書きガイドは一律 15,012 行の仮定。part A の `services_raw.tsv` の toc_local_pages で置き換えると精度が上がる（未実施）。
  OUT に割り当てた REST 5,965 operation・az 70 + 1,851 コマンドは含まない。UNASSIGNED の az 180 + 2,205 コマンドも含まない。
  期間の 119.6 rounds/day は GCP の並列投入の実績で、Azure で同じ並列度を出せる保証はない。

## 7. 検査スクリプト（計画 0-11 / 0-12）

- `$Z/tools/check_skills.py SKILLS_ROOT 'azure-*' [--old-names TSV] [--require-license] [--doc-tiers $Z/data/doc_sources.tsv]`:
  frontmatter 3 キー・name 規則、description（400 字・先頭 2 種の prefix・禁止 lead word 21 語・旧名が先頭 160 字。旧名表は `skill, old_name` 形式か、
  part A の `old_names.tsv` + `--services-assign data/assign.tsv`）、`source:` と fence、`## Notes` の `- Source: https://` 行と、その行の取得日（YYYY-MM-DD）
  と識別子（git_commit_id / SHA / タグ / api-version）、H2 の順序、Learn の混入物（`::: moniker` / `::: zone` / `:::image` / `[!INCLUDE` / `[!div` / `#tab/` / `[!VIDEO`）、
  en-us 以外の locale の URL（ja-jp 等）、ルート外リンク・リンク切れ、参照本文の日本語、LICENSE.md と SKILL.md のリンク、tier の決定（10.5 で決定に合わせて変更。
  第 1 版は tier 2 / 3 の `source:` をすべて拒否していた）。
  `> [!NOTE]` 等の alert は既存スキル（docker 等）でも使っており GitHub が描画するため混入物に数えない。
- `$Z/tools/check_coverage.py {assign|rest|az|rbac} DATA_DIR (ASSIGN_TSV | --provisional) [SKILLS_ROOT SKILL] [--core-only]`:
  REST は `source:` に `specification/<spec_path>/` を含むページの `### \`<operationId>\`` 見出しで unit 単位に照合（operationId の重複対策）、
  az は `### az <command>` 見出し、RBAC は `references/rbac/` の `| \`<op>\` |` 行とロール GUID で照合。
  assign は REST unit・az グループ・RBAC provider の孤児・重複・余剰。
- 自己テスト `$Z/tools/selftest_checks.py`（合成スキル azure-governance-cost を `$S/selftest2` に作る。REST 46 unit・1,763 operation で、
  別 unit と重複する operationId（`Operations_List`）を 1 unit からだけ消す注入も検出する。旧名は `skill, old_name` の合成表で確かめた）:

```text
$ python3 -I $Z/tools/selftest_checks.py $Z/data $S/selftest2      （全文 $Z/data/selftest_checks.txt、exit 0）
synthetic azure-governance-cost rest ops / az cmds / rbac ops / roles = (1763, 506, 1258, 24)
check_skills clean -> exit 0 | skills checked: 1 pages: 49 findings: 0
check_coverage rest clean -> exit 0 | azure-governance-cost: rest units 46 operations 1763 missing=0 []
check_coverage az clean -> exit 0 | azure-governance-cost: az commands 506 missing=0 []
check_coverage rbac clean -> exit 0 | azure-governance-cost: rbac operations 1258 roles 24 missing=0 (roles 0) []
check_skills inject old_name_missing -> exit 1 | NG azure-governance-cost: 旧名 'Azure Migrate' が description の先頭 160 字にない
check_skills old_name_present -> exit 0 | skills checked: 1 pages: 49 findings: 0
check_skills inject desc_banned -> exit 1 | NG azure-governance-cost: 禁止 lead word Functions
check_skills inject desc_long -> exit 1 | NG azure-governance-cost: description 566 字 > 400
check_skills inject fm_extra_key -> exit 1 | NG azure-governance-cost: frontmatter キー ['name', 'description', 'user-invocable', 'model']
check_skills inject moniker -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '::: moniker' (line 13)
check_skills inject jajp -> exit 1 | NG azure-governance-cost/references/guides/ops.md: en-us 以外の locale の URL (ja-jp)
check_skills inject outside_link -> exit 1 | NG azure-governance-cost/references/guides/ops.md: ルート外リンク ../../../hono/SKILL.md
check_skills inject japanese_body -> exit 1 | NG azure-governance-cost/references/guides/ops.md: 参照本文に日本語 (line 13)
check_skills inject no_fence -> exit 1 | NG azure-governance-cost/references/guides/ops.md: fenced code block なし
check_skills inject no_source_note -> exit 1 | NG azure-governance-cost/references/guides/ops.md: ## Notes に `- Source: https://` 行なし
check_skills inject source_no_ident -> exit 1 | NG azure-governance-cost/references/guides/ops.md: `- Source:` 行に取得日（YYYY-MM-DD）と識別子（git_commit_id / SHA / タグ / api-version）がない
check_skills inject tier2_source -> exit 1 | NG azure-governance-cost/references/guides/ops.md: source が tier 2（明示ライセンスなし / 要判断）の URL
check_coverage rest inject missing_rest -> exit 1 | azure-governance-cost: rest units 46 operations 1763 missing=1 ['advisor/resource-manager/Microsoft.Advisor/Advisor:AdvisorScores_Get']
check_coverage rest inject missing_rest_dup -> exit 1 | azure-governance-cost: rest units 46 operations 1763 missing=1 ['advisor/resource-manager/Microsoft.Advisor/Advisor:Operations_List']
check_coverage az inject missing_az -> exit 1 | azure-governance-cost: az commands 506 missing=1 ['az advisor configuration list']
check_coverage rbac inject missing_rbac -> exit 1 | azure-governance-cost: rbac operations 1258 roles 24 missing=1 (roles 0) ['Microsoft.Chaos/register/action']
check_coverage assign provisional -> exit 1 | ids 916 orphans 121 ['rest:Microsoft.Addons', ...
check_coverage assign complete table -> exit 0 | ids 1031 orphans 0 [] duplicates 0 [] extra 0 []
check_coverage assign inject duplicate -> exit 1 | ids 1031 orphans 0 [] duplicates 1 ["az:storage -> ['OUT', 'azure-storage-account']"] extra 0 []
SELFTEST PASS
```

- 既存スキル `windows-winui-controls`（Learn 由来）に走らせた誤検出確認: 混入物・locale・リンクの指摘は 0 件（出たのは旧規約由来の
  `source:` なし 88 / Notes の Source 行なし 86 / H2 の Events・Methods 節 19 / prefix 1 のみ）。

## 8. 未解決・ユーザー確認事項

1. （**決定済み 2026-12-02、decisions.md**）**ライセンス tier 2**（冒頭のゲート）: AKS / Foundry・AI Search・ML / Cosmos DB / Key Vault / PostgreSQL・MySQL / ACR / Defender / Architecture Center の
   手書きガイドをどうするか（a: 機械生成部分のみ、b: Microsoft に確認、c: 保留）。
2. （**決定済み 2026-12-02**）**tier 3**: entra-docs（LICENSE は MIT、README は CC-BY + MIT）、azurerm（MPL-2.0）の扱い。
3. **取得方式の変更**: tier 1 の本文を Learn の描画ページではなく公開ミラーの Markdown（`git_commit_id` で pin）から取ることの可否（part A の方式との調整）。
4. **PR の上限**: brief は 1 PR ≤ 1,500 行、計画は約 3〜4k 行（上限 5k）。どちらで数えるか（見積もりは両方）。
5. **REST の例**: operation ごとに 1 件入れると 110 万行。代表例のみ / リンクのみ / 入れないの選択。
6. **az 拡張**: 収録するか（コアのみなら −154,514 行）。照合の正を docs（azure-docs-cli）にすることの承認。
7. **割り当て**: az 290 グループと RBAC の一部は仮規則。part A の新スキル 14 件を採るなら az の割り当てを A の名前で作り直す（orphans 106 は az のみ）。
   見積もりの新スキルの az 行数は 0（仮規則が計画の 27 名しか知らないため。例: `ml` は azure-foundry-models に入る）。
   part A の `assign_providers.tsv` は spec unit 2 件のパス変更（2 章）を反映していない。
8. Python SDK の各パッケージの repo 版は未計測（タグからのみ）。

## 9. 作成・更新したファイル

- スクリプト（`$Z/tools/`）: `html2text.py`、`doc_sources.py`、`rest_inventory.py`、`rest_measure.py`、`az_dump.py`、`az_inventory.py`、
  `sdk_inventory.py`、`rbac_inventory.py`、`make_assign_b.py`、`estimate.py`、`check_skills.py`、`check_coverage.py`、`selftest_checks.py`
- データ（`$Z/data/`）: `microsoftdocs_public_repos.tsv`、`lic_sample_pages_meta.txt`、`doc_sources.tsv`、`rest_providers.tsv`、`rest_ops.tsv`、
  `rest_measure.tsv`、`tool_versions.tsv`、`az_groups.tsv`、`az_commands.tsv`、`az_core_commands.tsv`、`sdk_packages.tsv`、`sdk_rust_cargo_versions.txt`、
  `rbac_roles.tsv`、`rbac_ops_by_provider.tsv`、`rbac_ops.tsv`、`assign_b.tsv`、`selftest_checks.txt`
- ライセンスの写し（`$Z/lic/`）: 18 リポジトリの LICENSE / LICENSE-CODE / ThirdPartyNotices / NOTICE / README、`_fetch_log.txt`、
  Learn と microsoft.com の Terms of Use（HTML とテキスト）
- 見積もり: `$Z/estimate.txt`、`$Z/estimate_provisional.txt`
- scratch（`$S`、消えてよい）: `specs/`（spec の sparse clone）、`docscli/`、`azdocs/`、`sdk-{js,python,rust}/`、`azvenv/`（713M）、`azhome/` `azconfig/`、`cratesio/`、`tags-*.txt`、`selftest/`
- `$R` で実行したのは読み取りの `git -C $R check-ignore -v _/tools/azure/x`（`_/` が gitignore 済みの確認）のみ。
- 不要な残置: `$Z/lic/` の 0 バイト・改行入りの名前のファイル 14 件（最初のループの失敗。`python3 -I -c` で数えて 14）


## 10. 第 2 版の見積もり（2026-12-02、ユーザー決定と part A の現行表を反映）

入力: part A の `assign.tsv` / `services.tsv` / `assign_providers.tsv` / `assign_az.tsv` / `assign_sdk.tsv` / `assign_rbac_ops.tsv` /
`assign_rbac_roles.tsv`、`decisions.md`（tier 2 は機械生成のみ・ガイドは URL と見出しだけ、tier 3 は厳しい方の表示で転記、azurerm docs は MPL-2.0 表示で転記）。
`assign_b.tsv`（第 1 版の暫定表）は使わない。スクリプト `$Z/tools/gen_sample.py`（全件の試作と実測）→ `$Z/data/gen_measure.tsv`、`$Z/tools/estimate2.py` →
`$Z/estimate2.txt`（PR 4,500 行）/ `$Z/estimate2_pr1500.txt`（PR 1,500 行）。

**tier の引き方**: サービスごとの tier は part A の `services.tsv` の `license_tier` 列（part A が本 part の判定規則（原本リポジトリ名の `-pr` を除いた名前が
MicrosoftDocs の公開リポジトリ一覧にあれば tier 1、entra-docs は tier 3）で付けたもの）を使った。本 part の `doc_sources.tsv`（標本 36 URL）と突き合わせると、
tier の付いた 35 URL のうち 34 件が最長一致のサービスと一致、不一致 0、対応するサービス行が無いもの 1（REST リファレンスの描画ページ）。
tier 不明（空欄）は対象内では Health Bot の 1 件で、tier 2 と同じ扱いにした。

### 10.1 機械生成ページの実測（全件を試作）

REST 584 unit・az 290 グループ・RBAC 152 provider + 507 ロールの全ページを計画の書式で `$S/gen/` に書き、部品ごとに行数とバイト数を測った
（説明文は spec / YAML のまま 1 行に畳み短縮しない。common-types への $ref は名前だけ）。

```text
$ python3 -I $Z/tools/gen_sample.py $S/specs/specification $S/docscli/docs-ref-autogen/Latest-version/latest $Z/data $S/gen $Z/data/gen_measure.tsv $S/azdocs/articles/role-based-access-control
az        full      pages=  290 items= 14730 lines=  534334 bytes=  30612058 lines/item=  36.3 bytes/line=  57.3
az        full_core pages=  290 items=  6238 lines=  236758 bytes=  13604018 lines/item=  38.0 bytes/line=  57.5
az        sig       pages=  290 items= 14730 lines=  373816 bytes=  24811451 lines/item=  25.4 bytes/line=  66.4
az        sig_core  pages=  290 items=  6238 lines=  164290 bytes=  11098075 lines/item=  26.3 bytes/line=  67.6
rbac_ops  ops       pages=  152 items= 18666 lines=   21554 bytes=   2315723 lines/item=   1.2 bytes/line= 107.4
rbac_role full      pages=  507 items=   507 lines=   31986 bytes=   1816480 lines/item=  63.1 bytes/line=  56.8
rbac_role list      pages=  507 items=   507 lines=     507 bytes=     89919 lines/item=   1.0 bytes/line= 177.4
rest      defs      pages=  584 items= 49084 lines=  464247 bytes=  22302804 lines/item=   9.5 bytes/line=  48.0
rest      examples  pages=  584 items= 23325 lines= 1582884 bytes=  57100901 lines/item=  67.9 bytes/line=  36.1
rest      ops       pages=  584 items= 23325 lines=  379976 bytes=  19745988 lines/item=  16.3 bytes/line=  52.0
rest      ops_table pages=  584 items= 23325 lines=   24493 bytes=   4326363 lines/item=   1.1 bytes/line= 176.6
```

ページ単位（1 ページ = REST は spec unit、az はトップレベルグループ、RBAC は provider / ロール。本番は GCP と同じく 1 ページ 1,500 行で分割する前提で、
分割前の大きさ。`$Z/data/gen_measure_perpage.txt`）:

```text
az        full      pages= 290 lines/page mean=  1842.5 median=    752 max=  50135 (network) | bytes/page mean=    105559 max=  3012792 | pages>1500 lines=87
az        full_core pages= 290 lines/page mean=   816.4 median=     16 max=  33625 (network) | bytes/page mean=     46910 max=  1958365 | pages>1500 lines=41
az        sig       pages= 290 lines/page mean=  1289.0 median=    516 max=  37829 (network) | bytes/page mean=     85557 max=  2591358 | pages>1500 lines=63
az        sig_core  pages= 290 lines/page mean=   566.5 median=     16 max=  24571 (network) | bytes/page mean=     38269 max=  1675484 | pages>1500 lines=33
rbac_ops  ops       pages= 152 lines/page mean=   141.8 median=     68 max=   1763 (Microsoft.CognitiveServices) | bytes/page mean=     15235 max=   257639 | pages>1500 lines=2
rbac_role full      pages= 507 lines/page mean=    63.1 median=     52 max=    248 (bda0d508-adf1-4af0-9c28-88919fc3ae06) | bytes/page mean=      3583 max=    28975 | pages>1500 lines=0
rbac_role list      pages= 507 lines/page mean=     1.0 median=      1 max=      1 (3bc748fc-213d-45c1-8d91-9da5725539b9) | bytes/page mean=       177 max=      686 | pages>1500 lines=0
rest      defs      pages= 584 lines/page mean=   794.9 median=    375 max=  14119 (awsconnector/resource-manager) | bytes/page mean=     38190 max=  1269183 | pages>1500 lines=67
rest      examples  pages= 584 lines/page mean=  2710.4 median=   1068 max=  74308 (awsconnector/resource-manager) | bytes/page mean=     97776 max=  2539682 | pages>1500 lines=230
rest      ops       pages= 584 lines/page mean=   650.6 median=    300 max=  13198 (network/resource-manager/Microsoft.Network/Network) | bytes/page mean=     33812 max=   665313 | pages>1500 lines=52
rest      ops_table pages= 584 lines/page mean=    41.9 median=     20 max=    840 (network/resource-manager/Microsoft.Network/Network) | bytes/page mean=      7408 max=   178585 | pages>1500 lines=0
```

| 部品 | 1 件あたり行 | バイト / 行 | 根拠 |
| --- | --- | --- | --- |
| REST operation（説明・パラメーター表・Responses、例なし） | 16.3 / operation | 52.0 | 実測（全件） |
| REST 例（先頭 x-ms-examples、operation ごと 1 件） | 67.9 / operation | 36.1 | 実測（全件） |
| REST 型（定義の表。unit のファイルにある全定義） | 9.5 / 型 | 48.0 | 実測（全件。到達しない型も含むので上振れ） |
| REST 縮退（1 operation 1 行の表） | 1.1 / operation | 176.6 | 実測 |
| az（説明・構文・フラグ表・例） | 36.3 / コマンド（コアのみ 38.0） | 57.3 | 実測（全件） |
| az 縮退（構文 + フラグ表） | 25.4 / コマンド | 66.4 | 実測 |
| RBAC operation 表 | 1.2 / operation | 107.4 | 実測 |
| RBAC ロール（権限表 + JSON） | 63.1 / ロール | 56.8 | 実測 |
| Terraform azurerm provider の docs（`website/docs`、1,672 ファイル） | 210,219 行 / 8,566,826 バイト | 40.8 | 原本の実測（v5.15.0 `78bd7e69`。転記は原文の行数のまま） |
| 手書きガイド | 129.2 / Learn ページ | 59.3 | **GCP の手書き 5,150 ページ・665,397 行・39,444,029 バイトの実測平均**（Azure での転記は未試作） |
| 転記するページ数 | — | — | part A の toc_local_pages（toc_url で重複除去、`/azure/templates`・`/rest/api/azure` を除外） |

```text
$ cd $S/azurerm/website/docs && find . -type f | wc -l ; find . -type f -exec cat {} + | wc -lc
    1672
  210219 8566826
（内訳: r 1,114 ファイル 162,270 行 / d 399・35,753 / list-resources 131・4,740 / guides 14・6,376 / actions 8 / ephemeral-resources 2 / functions 2 + 索引・6.0 移行ガイド）
```

**まだ仮定のもの**: 何ページ転記するか（「全ページ」と「GCP 並みの 1 スキル 140 ページ上限」の 2 通り）、ガイドの密度（GCP の値を借用）、tier 2 索引（1 ページ 1 行 + 1 サービス 20 行、
120 B/行）、SDK のパッケージ一覧（1 行 / パッケージ + 20 行、150 B/行）、samples（サービススキルごと 1,200 行、45 B/行）、索引スキル（全 376 サービス × 40 行、60 B/行）、
azurerm docs を蒸留せず原文の行数で転記すること、ラウンド（GCP の中央値 手書き 4 / 機械生成 2）と速度（GCP 実績 119.6 rounds/day）。
数えていないもの: ARM テンプレートリファレンス（`/azure/templates` 44,330 ページ。Azure/bicep-types-az（MIT）から生成できるが未計測）、REST リファレンスの描画ページ
（`/rest/api/azure` 26,786、spec から生成するので重複）、OUT（REST 6,495 operation・az 3,887 コマンド（コア 399）・RBAC operation 3,115）。

### 10.2 RBAC の "Next steps" 行

`rbac_inventory.py` の permissions 解析で `## Next steps` 節を provider にしないよう直し、`rbac_ops_by_provider.tsv` を上書きした（削除はしていない）。

```text
$ grep -c 'Next steps' $Z/data/rbac_ops_by_provider.tsv      （修正前）18
$ python3 -I $Z/tools/rbac_inventory.py $S/azdocs/articles/role-based-access-control $Z/data/rbac_roles.tsv $Z/data/rbac_ops_by_provider.tsv $Z/data/rbac_ops.tsv
roles_index_rows=506 role_sections=507 roles_with_json=507 unique_role_ids=507 providers=152 provider_sections=152 actions=14634 data_actions=4032 unique_operations=18074
$ grep -c 'Next steps' $Z/data/rbac_ops_by_provider.tsv      （修正後）0 ; wc -l → 153（見出し + 152）
```

part A の `assign_rbac_ops.tsv`（152 行）とは provider 152 件で全件一致。

### 10.3 割り当ての照合（part A の現行表）

```text
$ python3 -I $Z/tools/make_assign_from_a.py $Z/data $Z/data/assign_kind.tsv    → rows 1030
$ python3 -I $Z/tools/check_coverage.py assign $Z/data $Z/data/assign_kind.tsv ; echo exit=$?
ids 1030 orphans 0 [] duplicates 0 [] extra 0 [] declared_shared 2 ['rbac:Microsoft.Authorization -> azure-bicep-arm;azure-governance-cost;azure-rbac-identity', 'rbac:Microsoft.Cache -> OUT;azure-redis']
exit=0
```

REST 588 / az 290 / RBAC provider 152 / ロール 507 / SDK 972 は part A の表と全件結合（欠け 0）。part A の表の `a;b` は「宣言した共有」として扱い、
重複は別行に同じ id が出たときだけ数える（check_coverage.py を変更）。見積もりでは共有 provider の operation 表を各スキルに数えた。
ロールの担当は part A の `assign_rbac_roles.tsv`（見積もりと check_coverage.py rbac で同じ規則）。317 ロールが複数スキルにまたがり、
担当する各スキルの `rbac/` に載せるとロールページは 31,986 → 119,498 行（3.7 倍。見積もりはこの重複込み）。
`azure-foundry-agents` のサービスは Azure Agent Grid（tier 1、3 ページ）だけで、Foundry Agent Service のページは part A の割り当てで `/azure/foundry`
（tier 2、azure-foundry-models の行）に含まれるため、ガイドはどちらも 0 に近い。

### 10.4 結果（`$Z/estimate2.txt`、PR 4,350 行 / 328,000 バイト = 4,500 / 340,000 から部分版 SKILL.md の 150 / 12,000 を引いた値）

スキルごと・手書き / 機械生成ごとに切り上げ。行数基準とバイト基準の PR 数を並べ、大きい方を採る（ほぼ全件で行数が律速）。

| 案 | ガイド | 総行数 | 総バイト | PR（行 / バイト / 採用） | ラウンド（中央値） | 期間（日、2〜5 ラウンド/PR） |
| --- | --- | --- | --- | --- | --- | --- |
| a 計画どおり（tier 決定適用） | 全ページ | 4,663,323 | 243.1MB | 1,114 / 784 / **1,115** | 3,380 | 28.3（18.6〜46.6） |
| b a から REST の例を除く | 全ページ | 3,555,198 | 202.8MB | 860 / 657 / **861** | 2,872 | 24.0（14.4〜36.0） |
| c b で az はコアのみ | 全ページ | 3,379,235 | 192.5MB | 823 / 629 / **824** | 2,798 | 23.4（13.8〜34.4） |
| d 表のみ（縮退） | 全ページ | 2,722,863 | 163.4MB | 671 / 542 / **675** | 2,500 | 20.9（11.3〜28.2） |
| a | GCP 並み（≤ 140 ページ/スキル） | 3,071,398 | 148.7MB | 749 / 498 / **750** | 1,920 | 16.1（12.5〜31.4） |
| b | GCP 並み | 1,963,273 | 108.4MB | 495 / 371 / **496** | 1,412 | 11.8（8.3〜20.7） |
| c | GCP 並み | 1,787,310 | 98.1MB | 458 / 343 / **459** | 1,338 | 11.2（7.7〜19.2） |
| d | GCP 並み | 1,130,938 | 69.0MB | 306 / 256 / **310** | 1,040 | 8.7（5.2〜13.0） |

- 計画の 27 スキルだけ（c 案・GCP 並み）: 1,351,294 行・342 PR。AWS の承認規模（358〜480 PR）に入るのは c（GCP 並み）、b（GCP 並み）は 496 でやや超える。
- azurerm provider の docs（210,219 行）は azure-terraform に入れ、どの案でも 52 PR（行数律速）になる。
- 転記対象の Learn ページ（tier 1 / 3、生成系 TOC 除外）は 16,414 ページ。全ページを GCP の密度で蒸留すると 2,120,743 行、GCP 並みの取捨なら 4,093 ページ・528,829 行。
- tier 2 の影響: ガイドが 0 行になったのは azure-cosmos-db-nosql（0/3）・azure-foundry-models（0/1）・azure-ai-search-services（0/11）・azure-machine-learning（0/3）・
  azure-redis（0/1）・azure-databricks（0/1、6,184 ページ）。azure-aks は 1/4（AKS 本体は tier 2、42 ページの関連サービス 1 件だけ tier 1）。
- 1 PR 1,500 行で数えた場合（`$Z/estimate2_pr1500.txt`）: 全ページ a 3,496 / b 2,677 / c 2,543 / d 2,058 PR、GCP 並み a 2,321 / b 1,502 / c 1,368 / d 883 PR
  （4,500 行の約 2.8〜3.1 倍）。
- 第 1 版（6 章）との差: 割り当てを part A の現行表に、行数を全件試作の実測に替え、手書きガイドを一律 15,012 行から「転記ページ数 × 実測密度」に替え、
  azurerm docs を足した。REST 例の実測（1,582,884 行）は第 1 版の式（1,100,810 行）より多い。

スキル別（a〜d はガイド全ページ、右 2 列は GCP 並みのガイド。`$Z/estimate2.txt` の表を整形。「新」は part A の新設提案）:

| スキル | 新設 | サービス t1・3 / t2 | 転記ページ | ガイド行（全ページ） | t2 索引 | REST op | az | ロール | a 行 / PR | b 行 / PR | c 行 / PR | d 行 / PR | b（GCP 並み）行 / PR | c（GCP 並み）行 / PR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| azure-services-index |  | 1/1 | 0 | 0 | 0 | 0 | 0 | 0 | 15,040 / 4 | 15,040 / 4 | 15,040 / 4 | 15,040 / 4 | 15,040 / 4 | 15,040 / 4 |
| azure-cli-azd |  | 3/2 | 168 | 21,706 | 108 | 35 | 123 | 0 | 29,692 / 8 | 28,076 / 8 | 26,275 / 7 | 25,762 / 7 | 24,458 / 7 | 22,657 / 6 |
| azure-bicep-arm |  | 7/1 | 676 | 87,341 | 0 | 281 | 177 | 308 | 138,302 / 33 | 126,505 / 30 | 126,363 / 30 | 93,446 / 23 | 57,252 / 14 | 57,110 / 14 |
| azure-rbac-identity |  | 4/0 | 449 | 58,012 | 0 | 145 | 84 | 313 | 97,157 / 23 | 88,117 / 21 | 87,816 / 21 | 61,484 / 15 | 48,193 / 12 | 47,892 / 12 |
| azure-functions-host |  | 2/0 | 465 | 60,080 | 0 | 41 | 207 | 3 | 73,688 / 18 | 71,654 / 18 | 70,023 / 18 | 67,825 / 17 | 29,662 / 8 | 28,031 / 8 |
| azure-app-service-swa |  | 3/0 | 349 | 45,092 | 0 | 774 | 325 | 10 | 117,335 / 28 | 83,324 / 20 | 81,851 / 20 | 57,183 / 14 | 56,320 / 14 | 54,847 / 14 |
| azure-container-apps-acr |  | 3/1 | 335 | 43,283 | 151 | 448 | 533 | 36 | 121,351 / 29 | 88,012 / 21 | 80,571 / 20 | 60,152 / 15 | 62,817 / 15 | 55,376 / 14 |
| azure-storage-account |  | 12/0 | 882 | 113,957 | 0 | 392 | 444 | 60 | 169,497 / 40 | 154,433 / 37 | 149,122 / 35 | 129,961 / 31 | 58,564 / 15 | 53,253 / 13 |
| azure-sdk-js |  | 1/0 | 36 | 4,651 | 0 | 0 | 0 | 0 | 5,069 / 3 | 5,069 / 3 | 5,069 / 3 | 5,069 / 3 | 5,069 / 3 | 5,069 / 3 |
| azure-sdk-python |  | 1/0 | 72 | 9,303 | 0 | 0 | 0 | 0 | 9,666 / 4 | 9,666 / 4 | 9,666 / 4 | 9,666 / 4 | 9,666 / 4 | 9,666 / 4 |
| azure-sdk-rust |  | 1/0 | 16 | 2,067 | 0 | 0 | 0 | 0 | 2,121 / 2 | 2,121 / 2 | 2,121 / 2 | 2,121 / 2 | 2,121 / 2 | 2,121 / 2 |
| azure-cosmos-db-nosql |  | 0/3 | 0 | 0 | 681 | 357 | 440 | 7 | 45,418 / 12 | 27,769 / 7 | 21,073 / 6 | 12,185 / 4 | 27,769 / 7 | 21,073 / 6 |
| azure-sql-relational |  | 5/3 | 619 | 79,977 | 617 | 1,160 | 599 | 14 | 234,143 / 55 | 140,062 / 33 | 135,632 / 32 | 99,165 / 24 | 78,173 / 19 | 73,743 / 18 |
| azure-service-bus-events |  | 7/0 | 762 | 98,453 | 0 | 544 | 496 | 29 | 161,332 / 38 | 136,367 / 32 | 132,912 / 31 | 112,886 / 27 | 56,002 / 14 | 52,547 / 13 |
| azure-monitor-insights |  | 4/0 | 837 | 108,143 | 0 | 574 | 419 | 213 | 223,797 / 53 | 164,381 / 39 | 157,221 / 38 | 122,262 / 30 | 74,326 / 18 | 67,166 / 17 |
| azure-foundry-models |  | 0/1 | 0 | 0 | 978 | 355 | 93 | 35 | 41,249 / 10 | 21,578 / 6 | 21,578 / 6 | 6,311 / 3 | 21,578 / 6 | 21,578 / 6 |
| azure-foundry-agents |  | 1/0 | 3 | 388 | 0 | 80 | 23 | 0 | 12,877 / 4 | 6,203 / 3 | 5,408 / 2 | 2,236 / 2 | 6,203 / 3 | 5,408 / 2 |
| azure-networking |  | 26/0 | 1,875 | 242,256 | 0 | 1,316 | 1,784 | 57 | 449,057 / 104 | 356,053 / 82 | 327,919 / 76 | 292,987 / 68 | 131,885 / 31 | 103,751 / 25 |
| azure-aks |  | 1/3 | 42 | 5,427 | 1,106 | 363 | 508 | 31 | 81,812 / 20 | 51,874 / 13 | 38,744 / 10 | 25,373 / 7 | 51,874 / 13 | 38,744 / 10 |
| azure-governance-cost |  | 14/3 | 553 | 71,449 | 228 | 980 | 345 | 291 | 201,222 / 47 | 140,327 / 33 | 134,581 / 32 | 82,867 / 20 | 86,966 / 21 | 81,220 / 20 |
| azure-key-vault-security |  | 6/5 | 209 | 27,003 | 888 | 729 | 348 | 31 | 107,531 / 26 | 66,669 / 16 | 64,129 / 16 | 37,441 / 9 | 57,754 / 14 | 55,214 / 14 |
| azure-ai-search-services |  | 0/11 | 0 | 0 | 1,472 | 1,036 | 92 | 5 | 124,370 / 29 | 46,708 / 12 | 46,600 / 12 | 5,950 / 2 | 46,708 / 12 | 46,600 / 12 |
| azure-virtual-machines |  | 12/0 | 1,401 | 181,014 | 0 | 790 | 626 | 41 | 306,968 / 71 | 245,309 / 57 | 239,283 / 56 | 200,722 / 47 | 82,383 / 20 | 76,357 / 19 |
| azure-apim-integration |  | 7/1 | 633 | 81,786 | 1,825 | 1,053 | 237 | 21 | 174,998 / 41 | 125,037 / 30 | 119,550 / 28 | 92,544 / 22 | 61,339 / 15 | 55,852 / 13 |
| azure-terraform |  | 1/0 | 60 | 7,752 | 0 | 2 | 1 | 0 | 219,456 / 52 | 219,379 / 52 | 219,332 / 52 | 219,217 / 52 | 219,379 / 52 | 219,332 / 52 |
| azure-architecture |  | 4/3 | 190 | 24,549 | 818 | 16 | 0 | 0 | 28,769 / 8 | 27,426 / 8 | 27,426 / 8 | 26,585 / 8 | 20,965 / 6 | 20,965 / 6 |
| azure-analytics |  | 5/1 | 1,954 | 252,463 | 64 | 642 | 495 | 6 | 339,962 / 79 | 302,373 / 71 | 295,057 / 69 | 267,082 / 63 | 67,998 / 17 | 60,682 / 15 |
| azure-app-dev-services | 新 | 5/0 | 480 | 62,018 | 0 | 238 | 189 | 7 | 107,902 / 26 | 82,142 / 20 | 80,693 / 20 | 68,679 / 17 | 38,212 / 10 | 36,763 / 10 |
| azure-backup-recovery | 新 | 4/0 | 748 | 96,644 | 0 | 552 | 331 | 19 | 181,987 / 43 | 140,695 / 33 | 131,714 / 31 | 107,000 / 26 | 62,139 / 15 | 53,158 / 13 |
| azure-communication-services | 新 | 2/0 | 523 | 67,573 | 0 | 213 | 74 | 0 | 89,442 / 21 | 79,837 / 19 | 77,583 / 19 | 70,723 / 17 | 30,352 / 8 | 28,098 / 8 |
| azure-databricks | 新 | 0/1 | 0 | 0 | 6,204 | 23 | 27 | 0 | 10,848 / 4 | 9,485 / 4 | 8,473 / 4 | 8,265 / 4 | 9,485 / 4 | 8,473 / 4 |
| azure-developer-tools | 新 | 4/0 | 211 | 27,262 | 0 | 250 | 95 | 8 | 55,585 / 14 | 40,655 / 10 | 38,554 / 10 | 31,224 / 8 | 31,481 / 8 | 29,380 / 8 |
| azure-enterprise-workloads | 新 | 4/0 | 295 | 38,115 | 0 | 311 | 223 | 2 | 84,333 / 21 | 59,163 / 15 | 51,406 / 13 | 45,581 / 12 | 39,136 / 10 | 31,379 / 8 |
| azure-health-data-services | 新 | 4/1 | 137 | 17,701 | 96 | 74 | 73 | 17 | 29,944 / 8 | 25,167 / 7 | 22,652 / 6 | 21,164 / 6 | 25,167 / 7 | 22,652 / 6 |
| azure-machine-learning | 新 | 0/3 | 0 | 0 | 597 | 514 | 296 | 7 | 53,647 / 13 | 32,920 / 9 | 22,636 / 6 | 10,607 / 4 | 32,920 / 9 | 22,636 / 6 |
| azure-migrate-transfer | 新 | 7/0 | 391 | 50,518 | 0 | 801 | 186 | 8 | 166,067 / 39 | 97,761 / 23 | 91,209 / 22 | 57,847 / 14 | 65,331 / 16 | 58,779 / 15 |
| azure-native-isv | 新 | 10/0 | 87 | 11,241 | 0 | 647 | 371 | 0 | 90,180 / 21 | 46,242 / 11 | 34,273 / 9 | 22,324 / 6 | 46,242 / 11 | 34,273 / 9 |
| azure-redis | 新 | 0/1 | 0 | 0 | 99 | 38 | 37 | 4 | 6,056 / 3 | 4,236 / 2 | 3,017 / 2 | 2,454 / 2 | 4,236 / 2 | 3,017 / 2 |
| azure-service-fabric | 新 | 1/0 | 407 | 52,586 | 0 | 344 | 80 | 2 | 82,585 / 20 | 71,447 / 18 | 71,447 / 18 | 56,072 / 14 | 36,949 / 10 | 36,949 / 10 |
| azure-specialized-services | 新 | 3/1 | 221 | 28,554 | 170 | 407 | 200 | 1 | 86,006 / 20 | 50,861 / 12 | 44,261 / 11 | 35,395 / 9 | 40,395 / 10 | 33,795 / 9 |
| azure-storage-solutions | 新 | 3/0 | 328 | 42,379 | 0 | 305 | 262 | 6 | 86,862 / 21 | 65,055 / 16 | 60,955 / 15 | 52,006 / 13 | 40,764 / 10 | 36,664 / 9 |

### 10.5 検査スクリプトの更新

- `check_skills.py`:
  - 混入物に clean_page.py の目印（`<!-- tabs-end -->` / `<!-- pivot:` / `<!-- moniker:` / `<!-- end -->`）、H1 末尾の ` | Microsoft Learn`、
    `accept=text/markdown` を足した（`::: zone` / `::: moniker` / `#tab/` は既存。part A の申し送り）。
  - `--doc-tiers` を decisions.md の決定に合わせて作り直した。part A の `services.tsv`（docs_path, license_tier）を受け、最長一致で tier を引く（標本 36 URL だけでなく全サービスの
    docs パス）。tier 2 / 不明の URL を source にするページは `## Notes` の `- Not transcribed:` 行と 200 字超の段落が無いことを条件に通す（URL と見出しだけの索引ページ）、
    tier 3（entra-docs）は CC BY 4.0 と MIT の表示、Terraform azurerm provider の docs は MPL-2.0 の表示を要求する。第 1 版は tier 3 も拒否していた。
- `check_coverage.py`: 割り当て表の `a;b` を宣言した共有として扱い（part A の表で exit 0）、rbac モードのロールの担当は part A の `assign_rbac_roles.tsv` から引く。
- 自己テスト（tier の決定の 6 通りと part A の表の照合を追加）:

```text
$ python3 -I $Z/tools/selftest_checks.py $Z/data $S/selftest4      （全文 $Z/data/selftest_checks.txt、exit 0）
synthetic azure-governance-cost rest ops / az cmds / rbac ops / roles = (1763, 506, 1258, 24)
check_skills clean -> exit 0 | skills checked: 1 pages: 49 findings: 0
check_coverage rest clean -> exit 0 | azure-governance-cost: rest units 46 operations 1763 missing=0 []
check_coverage az clean -> exit 0 | azure-governance-cost: az commands 506 missing=0 []
check_coverage rbac clean -> exit 0 | azure-governance-cost: rbac operations 1258 roles 24 missing=0 (roles 0) []
check_skills allowed tier2_marker_ok -> exit 0 | skills checked: 1 pages: 49 findings: 0
check_skills allowed tier3_ok -> exit 0 | skills checked: 1 pages: 49 findings: 0
check_skills allowed azurerm_ok -> exit 0 | skills checked: 1 pages: 49 findings: 0
check_skills inject old_name_missing -> exit 1 | NG azure-governance-cost: 旧名 'Azure Migrate' が description の先頭 160 字にない
check_skills old_name_present -> exit 0 | skills checked: 1 pages: 49 findings: 0
check_skills inject desc_banned -> exit 1 | NG azure-governance-cost: 禁止 lead word Functions
check_skills inject desc_long -> exit 1 | NG azure-governance-cost: description 566 字 > 400
check_skills inject fm_extra_key -> exit 1 | NG azure-governance-cost: frontmatter キー ['name', 'description', 'user-invocable', 'model']
check_skills inject moniker -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '::: moniker' (line 13)
check_skills inject jajp -> exit 1 | NG azure-governance-cost/references/guides/ops.md: en-us 以外の locale の URL (ja-jp)
check_skills inject outside_link -> exit 1 | NG azure-governance-cost/references/guides/ops.md: ルート外リンク ../../../hono/SKILL.md
check_skills inject japanese_body -> exit 1 | NG azure-governance-cost/references/guides/ops.md: 参照本文に日本語 (line 13)
check_skills inject no_fence -> exit 1 | NG azure-governance-cost/references/guides/ops.md: fenced code block なし
check_skills inject no_source_note -> exit 1 | NG azure-governance-cost/references/guides/ops.md: ## Notes に `- Source: https://` 行なし
check_skills inject source_no_ident -> exit 1 | NG azure-governance-cost/references/guides/ops.md: `- Source:` 行に取得日（YYYY-MM-DD）と識別子（git_commit_id / SHA / タグ / api-version）がない
check_skills inject tier2_source -> exit 1 | NG azure-governance-cost/references/guides/ops.md: source が tier 2（明示ライセンスなし）の URL で、## Notes に `- Not transcribed:` 行なし
check_skills inject tabs_end -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '<!-- tabs-end -->' (line 13)
check_skills inject pivot_marker -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '<!-- pivot:' (line 13)
check_skills inject moniker_marker -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '<!-- moniker:' (line 13)
check_skills inject end_marker -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '<!-- end -->' (line 13)
check_skills inject zone -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '::: zone' (line 13)
check_skills inject accept_query -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 'accept=text/markdown' (line 13)
check_skills inject h1_learn_suffix -> exit 1 | NG azure-governance-cost/references/guides/ops.md: Learn の混入物 '# Overview | Microsoft Learn\n' (line 5)
check_skills inject tier2_long_prose -> exit 1 | NG azure-governance-cost/references/guides/ops.md: source が tier 2 の URL なのに 200 字を超える段落 1 件（ガイド本文の転記の疑い）
check_skills inject tier3_no_attr -> exit 1 | NG azure-governance-cost/references/guides/ops.md: source が tier 3（entra-docs）の URL だが CC BY 4.0 の表示なし
check_skills inject azurerm_no_mpl -> exit 1 | NG azure-governance-cost/references/guides/ops.md: source が Terraform azurerm provider の docs だが MPL-2.0 の表示なし
check_coverage rest inject missing_rest -> exit 1 | azure-governance-cost: rest units 46 operations 1763 missing=1 ['advisor/resource-manager/Microsoft.Advisor/Advisor:AdvisorScores_Get']
check_coverage rest inject missing_rest_dup -> exit 1 | azure-governance-cost: rest units 46 operations 1763 missing=1 ['advisor/resource-manager/Microsoft.Advisor/Advisor:Operations_List']
check_coverage az inject missing_az -> exit 1 | azure-governance-cost: az commands 506 missing=1 ['az advisor configuration list']
check_coverage rbac inject missing_rbac -> exit 1 | azure-governance-cost: rbac operations 1258 roles 24 missing=1 (roles 0) ['Microsoft.Chaos/register/action']
check_coverage assign provisional -> exit 1 | ids 915 orphans 120 ['rest:Microsoft.Addons', 'rest:Microsoft.AzureData', 'rest:Microsoft.ConnectedCache', 'rest:Microsoft.DevSpaces', 'rest:Microsoft.DevTestLab', 'rest:Microsoft.LabServices', 'rest:
check_coverage assign complete table -> exit 0 | ids 1030 orphans 0 [] duplicates 0 [] extra 0 [] declared_shared 0 []
check_coverage assign inject duplicate -> exit 1 | ids 1030 orphans 0 [] duplicates 1 ["az:storage -> ['OUT', 'azure-storage-account']"] extra 0 [] declared_shared 0 []
check_coverage assign part A table (declared shares) -> exit 0 | ids 1030 orphans 0 [] duplicates 0 [] extra 0 [] declared_shared 2 ['rbac:Microsoft.Authorization -> azure-bicep-arm;azure-governance-cost;azure-rbac-identity', 'rbac:Microsoft.Cache -> OUT;azure-redis']
SELFTEST PASS
```

### 10.6 作成・更新したファイル（第 2 版）

- 新規: `$Z/tools/gen_sample.py`、`$Z/tools/estimate2.py`、`$Z/tools/make_assign_from_a.py`、`$Z/data/gen_measure.tsv`、`$Z/data/gen_measure_summary.txt`、
  `$Z/data/gen_measure_perpage.txt`、`$Z/data/assign_kind.tsv`、`$Z/estimate2.txt`、`$Z/estimate2_pr1500.txt`、`$Z/phase0-summary.md`
- 更新: `$Z/tools/rbac_inventory.py`（Next steps 除外）、`$Z/data/rbac_ops_by_provider.tsv` / `rbac_roles.tsv` / `rbac_ops.tsv`（再生成）、
  `$Z/tools/check_skills.py` / `check_coverage.py` / `make_assign_from_a.py` / `selftest_checks.py`、`$Z/data/selftest_checks.txt`
- scratch: `$S/gen/`（試作ページ: rest 584・az 293。az の 3 件は初回のファイル基準の版の残り。RBAC はファイルに書かず測定のみ）、`$S/azurerm/`（v5.15.0 の docs）、
  `$S/selftest3/`・`$S/selftest4/`
