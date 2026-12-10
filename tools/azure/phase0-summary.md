# Azure Phase 0 まとめ（part A + part B、2026-12-02）

詳細と根拠のコマンド出力は `phase0-A.md`（docs 側）・`phase0-B.md`（spec / CLI / SDK / RBAC / ライセンス / 見積もり / 検査）、ユーザー決定は `decisions.md`。
パス: `Z=/Users/nancy/fandhe/agent-skills/agent-reference-skills/_/tools/azure`。

## 1. 取得方式（part A）

- en-us ページを `curl` に `Accept: text/markdown` を付けて取得する（`a_fetch.py md`）。標本 28 ページすべてが `text/markdown`。`llms.txt` は無い（404）。
- サーバー側での切断は無い。REST Create（412,526 B）と `az storage account`（149,467 B）は 1 回で全部取れた。「100K 字で切れる」のは WebFetch の制限。
- 並列度: learn.microsoft.com へ 970 リクエストを送り、429 / 503 は 0 件。既定は 4 並列、8 並列も実測で問題なし。
- 後処理は `clean_page.py` → `split_sections.py` の順。researcher は Read の行範囲指定で読む。
- 既知の欠陥:
  - 表セル内の `<br>` が消える（`--html` で 215 か所を戻せたが、7 か所は戻せない）。
  - Go のコードは改行が落ちる（Go は対象外）。
  - Markdown の H1 は記事の見出しではなく `<title>` になる。
  - moniker の版が混在して返るページがある（`--moniker` で選ぶ）。
  - コールアウトの終わりの印が無い。
- 未決: 転記の元を Learn の Markdown にするか、公開ミラーの原本にするか（6 章の 4）。

## 2. ライセンス（part B）と決定

| tier | 条件 | 件数（376 サービス） | 決定（2026-12-02） |
| --- | --- | --- | --- |
| 1 | 原本に公開ミラーがある（文書 CC BY 4.0・コード MIT。azure-docs / compute / dev / monitor / sql / cli 等） | 210 | 転記する。各スキルに LICENSE.md（CC BY 4.0 + MIT の全文）を置き、SKILL.md に出典節を置く |
| 2 | 公開ミラーなし（AKS、Foundry / AI Search / ML、Cosmos DB、Key Vault、PostgreSQL、ACR、Defender、Architecture Center、Databricks 等） | 113 | **機械生成だけで作る**（REST spec・az・SDK・RBAC の一覧）。ガイドは URL と見出しのみ |
| 3 | entra-docs（LICENSE ファイルは MIT、README は CC BY 4.0 + MIT） | 21 | 厳しい方に合わせて転記し、CC BY 4.0 と MIT の両方を表示する |
| — | Terraform azurerm provider の docs（MPL-2.0） | — | 該当ページに MPL-2.0 の表示を付けて転記する |
| 空欄 | tier を決められなかったもの | 32 | 対象内では Health Bot の 1 件だけ。見積もりでは tier 2 として扱った |

- 機械生成の元はいずれも MIT か CC BY: `Azure/azure-rest-api-specs`・`Azure/azure-cli`・SDK 3 言語・Bicep・azd は MIT。RBAC の元の `MicrosoftDocs/azure-docs` は CC BY 4.0。
- Learn の利用規約は既定では「個人・非商用」。ただし、明示ライセンスがあればそれが優先される。

## 3. pin（2026-12-02 取得）

| 対象 | pin |
| --- | --- |
| Terraform azurerm provider docs | `v5.15.0`（`78bd7e69`）の `website/docs` 1,672 ファイル・210,219 行（MPL-2.0 の表示付きで転記） |
| REST spec | `Azure/azure-rest-api-specs` main `c3502379990ac2bf75ebc51f71327a817efa3f39`（現行のリリースタグは無い）。各 operation は api-version で示す |
| az CLI | `azure-cli-2.94.0`（`eb893a4d`）。リファレンス YAML は `MicrosoftDocs/azure-docs-cli` `e3f9c4ae51ac` |
| Bicep / azd / azurerm | `v0.49.2`（`b34271ac`）/ `azure-dev-cli_1.40.0`（`f4b6582b`）/ `v5.15.0`（`78bd7e69`） |
| RBAC | `MicrosoftDocs/azure-docs` `4609470fe77f`（`articles/role-based-access-control/`） |
| SDK | パッケージ単位のタグ（JS `@azure/<pkg>_<ver>`、Python `<pkg>_<ver>`、Rust `<crate>@<ver>`）。core / identity の最新 stable で pin |
| Rust | GA は core / identity / storage blob・queue / cosmos / keyvault の計 18 crate。Event Hubs は 0.16。Service Bus は未公開。mgmt は keyvault 0.1.0 のみ。docs.rs は版付き URL で取得可 |
| Learn ページ | 取得日と `git_commit_id` で pin。tier 1 は公開ミラーで同じ SHA を開ける |

## 4. 件数

| 対象 | 件数 |
| --- | --- |
| サービス（part A） | 376 行（計画のスキル 170 / 新設提案 54 / OUT 152）。状態は GA 279、retired 56、dead-link 23、retiring 13 ほか |
| REST | 588 spec unit / 468 provider。収録対象は 23,325 operation（stable 18,126、preview のみ 4,866、stable-in-preview-tag 333）。旧版として落とすのは 4,511（readme の tag 規則） |
| az | 14,325 コマンド（コア 6,238、拡張 214 個）/ 290 グループ |
| RBAC | 組み込みロール 507、provider 152、operation 18,074（Action 14,634 + DataAction 4,032） |
| SDK | 972 ディレクトリ（JS: mgmt 308 / data 148、Python: mgmt 300 / data 152、Rust: 公開 21 crate） |

## 5. 割り当てと見積もり

割り当て（part A の現行表を `check_coverage.py assign` で照合）:
- 孤児 0、重複 0、余剰 0（exit 0）。
- 宣言した共有が 2 件: Microsoft.Authorization は 3 スキル、Microsoft.Cache は退役側の OUT と azure-redis。
- 確認待ち（`confirm` 付き）のサービスが 26 行。
- 新設提案は 14 スキル。計画の 27 と合わせて 41 名で、既存の公式スキルとの名前の衝突は 0。

見積もり（`estimate2.txt`）の前提:
- tier の決定を適用した（tier は part A の `services.tsv` の license_tier。本 part の標本 36 URL とは 34/34 一致）。
- 機械生成は全件を試作した実測値。
- azurerm provider の docs（210,219 行）を azure-terraform に入れた。
- PR は 4,500 行 / 340KB から部分版 SKILL.md の分を引いた 4,350 行 / 328,000 バイトで数えた。ほぼ全件で行数が律速。
- ラウンドは手書き 4、機械生成 2、期間は 119.6 rounds/day。

| 案 | ガイド全ページ: 行 / PR / 日 | GCP 並みのガイド（≤ 140 ページ/スキル）: 行 / PR / 日 |
| --- | --- | --- |
| a 計画どおり | 466 万 / 1,115 / 28.3 | 307 万 / 750 / 16.1 |
| b REST の例なし | 356 万 / 861 / 24.0 | 196 万 / 496 / 11.8 |
| c b + az はコアのみ | 338 万 / 824 / 23.4 | 179 万 / 459 / 11.2 |
| d 表のみ（縮退） | 272 万 / 675 / 20.9 | 113 万 / 310 / 8.7 |

- 日数は 1 PR あたり 2〜5 ラウンドとすると、全ページの案で 11.3〜46.6 日、GCP 並みの案で 5.2〜31.4 日。
- AWS の承認規模（358〜480 PR）に入るのは c（GCP 並み、459 PR）。b（GCP 並み）は 496 PR でやや超える。計画の 27 スキルだけなら c（GCP 並み）で 135 万行・342 PR。
- 実測した 1 件あたりの値:
  - REST: operation 16.3 行（例は 1 件 67.9 行）、型 9.5 行。
  - az: 36.3 行/コマンド。
  - RBAC: ロール 63.1 行、operation 1.2 行。
  - ガイド: 129.2 行/ページ（GCP の実測を借用）。
- まだ仮定のもの:
  - 転記するページ数（全ページか GCP 並みか）。
  - ガイドの密度（GCP の値を借りている）。
  - tier 2 索引・SDK 一覧・samples・索引スキルの行数。
  - azurerm docs を原文の行数のまま転記すること。
  - ラウンド数と速度。
- 数えていないもの:
  - ARM テンプレートリファレンス（`/azure/templates` 44,330 ページ。`bicep-types-az`（MIT）から生成可）。
  - OUT（REST 6,495 operation・az 3,887 コマンド）。

## 6. 残っているユーザー判断（A・B の重複を除いた一覧）

1. **規模の案**: a〜d のどれにするか、ガイドを全ページにするか GCP 並みに取捨するか。中身は次の 3 点。
   - REST の例を operation ごとに入れるか（例だけで 158 万行）。
   - az 拡張を収録するか（コアのみなら機械生成が約 18 万行減る）。
   - ガイドの範囲（転記対象 16,414 ページ全部か、スキルあたり 140 ページ程度か）。
2. **新設提案 14 スキル**の採否と名前（A）。特に次の 4 件は「対象外」の選択肢もある。
   - azure-databricks（tier 2 で 6,184 ページ。機械生成だけなら小さい）
   - azure-native-isv
   - azure-specialized-services
   - azure-enterprise-workloads
3. **退役告知が出ているものを「索引のみ」にする規則**（A）。Spring Apps・Dev Box・Data Share・Custom Vision 等の 13 行が該当する。
4. **転記の元**:
   - A の案: Learn の Markdown を転記し、公開ミラーは pin と照合に使う。理由は、ミラーの原本に `[!INCLUDE]` が 19 件、`:::code` が 9 件未展開で残っているため。
   - B の案: tier 1 は公開ミラーの Markdown を `git_commit_id` で pin して取る。
   - 表や H1 が要るページだけ HTML も取り、`--html` で復元するかも合わせて決める。
5. **`confirm` 付きの割り当て 26 行**（A）。Connectors（1,821 ノード、Power Platform と共有）、Operator Service Manager / Windows ESU / Connected Cache を OUT にするか等。
6. **RBAC ロールの載せ方**: 317 ロールが複数スキルにまたがる。
   - 担当する各スキルに載せると 119,498 行（見積もりはこの値）。
   - 1 スキルにだけ載せて他は名前で参照するなら 31,986 行。
7. **巨大な az グループ**（network 1,447・monitor 361 等）をスキル内のサブグループに分けるか、スキルを分けるか（A）。
8. **ARM テンプレートリファレンス**（`/azure/templates`、44,330 ページ）を `bicep-types-az` から生成して `azure-bicep-arm` に入れるか（未見積もり）。
9. Anomaly Detector / Metrics Advisor / Content Moderator / LUIS の退役状況を確認する（A、未確認のまま収録側に置いた）。Health Bot の tier（不明）も確認する。
10. PR 上限は 4,500 行 / 340KB で数えた。brief の 1,500 行で数えると約 2.8〜3.1 倍になる（`estimate2_pr1500.txt`: GCP 並みの c で 1,368 PR）。
11. azurerm provider の docs（210,219 行・52 PR）を全部転記するか、resource / data source の一覧と主要ページに絞るか。

決定済み（`decisions.md`）: tier 2 は機械生成のみ、tier 3 は厳しい方に合わせて転記。
