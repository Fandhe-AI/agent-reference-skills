# Azure 手書きガイドのパイプライン（brief-guides.md、2026-12-02）

担当: ページ棚卸し・取得と整形・PR 単位（unit）・issue テンプレートと試行。`Z=<REPO_ROOT>/_/tools/azure`、
`S=<SCRATCH>/azure`。
数値はすべて下のコマンドの出力の転記。取得は learn.microsoft.com の en-us だけ（UA `Mozilla/5.0 (docs-research)`）。Azure のログイン・API・認証情報は
使っていない。ファイルの削除なし、`sed -i` は 1 回だけ誤って使った（6 章の申告）、リポジトリの作業ツリーで git を使っていない。**現行は 8 章（unit v8）。7 章は v7、1〜6 章は v6 時点の記録。**
 layout.md（v1.3、7 章は v1.4）に従った（予約カテゴリ名
`rest` / `cli` / `rbac` / `docs-index` を避ける、手書きページの `source:` は Learn の en-us URL、ページ上限 1,500 行 / 100,000 B）。

## 1. 棚卸し（task 1、`tools/guide_inventory.py`）

方式: 担当が OUT 以外・tier 1 / 3 のサービスの toc.json を TOC ごとに 1 回歩き、href を en-us の絶対パスに解決（`?view=` 以外のクエリは落とす）。
担当は**ページ単位**で、全 376 サービスの docs_path と TOC ディレクトリの最長前方一致で決める（TOC の持ち主の tier を信用しない。例: storage/blobs の
TOC は tier 2 の `/azure/well-architected/...` を指す）。機械生成の担当（`/azure/templates`・`/rest/`・SDK の API リファレンス・RBAC の built-in-roles /
permissions / resource-provider-operations・az リファレンスとその索引ページ）と Go のページを除く。カテゴリは TOC（docset）ごと、80 ページ以上は TOC の
節で割り、1 スキル 22 以下。

```text
$ python3 -I $Z/tools/guide_inventory.py $Z/data $Z/data/guides     （出力 $Z/data/guides/_inventory_run.txt）
pages=15495 excluded=2816 dup_target=0 max_categories=22
  tocs_walked=156 hrefs=22314 urls=18305 dup_href=3180 non_learn=829 only_in_foreign_toc=96 toc_file_missing=6
  excluded: no owning service=1628 / generated reference=473 / owner tier 2=271 / owner OUT=263 / generated=126 /
            index skill has no hand guides=33 / Go=16
```

- 除外の「no owning service」1,628 の内訳上位: `/kusto` 1,166（KQL リファレンス。Data Explorer の TOC から張られるがサービス行が無い）、
  `/stream-analytics-query` 122、`/sql` 99、`/answers` 42、`/troubleshoot` 40。
- `toc_file_missing=6` は TOC を持たないハブ（Governance・Messaging services・SRE・compliance・containers・/azure/developer/）。
- `/azure/developer/`（33 ページ）は担当が azure-services-index のため除外した（索引スキルは手書きガイドを持たない）。

## 2. 取得と整形（task 2、`tools/guide_fetch.py`）

```text
$ python3 -I $Z/tools/guide_fetch.py md $S/guides/raw $Z/data/guides/_fetch_log.tsv     （19 ページの試行の後に全件）
md: requested=15515 elapsed=3943s rate=3.94/s statuses={200: 15511, -1: 4} throttled=0
$ python3 -I $Z/tools/guide_fetch.py html $S/guides/raw $Z/data/guides/_fetch_log.tsv   （Markdown のフェンス外に表があるページだけ）
html: requested=7248 elapsed=1847s rate=3.93/s statuses={200: 7248} throttled=0
$ python3 -I $Z/tools/guide_fetch.py html-urls $S/guides/raw $Z/data/guides/_fetch_log.tsv $Z/data/guides/_code_tab_nohtml_urls.txt
html: requested=92 elapsed=23s rate=3.94/s statuses={200: 92} throttled=0     （表は無いがフェンス内に語の後のタブがあるページ）
$ python3 -I $Z/tools/guide_fetch.py clean $S/guides/raw $Z/data/guides/pages     （guide_clean_page.py を使う最終版）
clean: pages=15495 statuses={'ok': 15306, 'duplicate': 115, 'not-fetched': 4, 'excluded-tier2': 70} manual_review=830 br_restored=27646 br_unrestored=6525 code_restored=519
```

- 並列 4・全体の投入間隔 0.25 秒。429 / 503 は 0 件（Markdown 15,515 + HTML 7,340 リクエスト）。
- `-1` の 4 件は learn 外への転送（techcommunity 1、GitHub のサンプル 3）で Markdown ではない → `not-fetched`。
- `duplicate` 115: 転送で同じ記事に着くページ（最終 URL で突合）。さらに unit 作成時に、転送の無い重複（同じ原本 `source_path` を別 URL で出す
  7 組。例 `create-first-function-cli-python` と `how-to-create-function-azure-cli`）を canonicalUrl 側だけ残した。
- `excluded-tier2` 70: TOC 上は tier 1 のサービスでも、ページの `original_content_git_url` が公開ミラーの無いリポジトリ（`azure-policy-autogen-docs` 54、
  `azure-docs-archive-pr` 6、`architecture-center-pr` 2 等）。ページ単位の tier で落とした。
- 版: moniker ブロックのあるページ（64）は `?view=` か `defaultMoniker` で `--moniker`。pivot は選ばずに残す（JS / Python 等を落とさない）。
- **整形器の修正（試行の指摘 16・17）**: 共有の `clean_page.py` は変えず、写しの `tools/guide_clean_page.py` で 2 点を直した。
  (1) `<br>` の直後がリンクのセルを戻せず「元から区切られていた」と数えていた（`[` を記法の隙間に許し、緩い判定をやめた）→ 戻せた数
  25,319 → 27,646、戻せない数は正直に 5,627 → 6,525（749 ページ）。(2) コードの改行が落ちて行が結合されたブロックを HTML の `<pre>` で置き換え
  （`code_restored=519`）。計測（`tools/guide_code_parity.py`、HTML のあるページのみ = 下限）: 修正前 `md_blocks_checked=42914 merged_blocks=319 pages=148
  by_lang={'json': 116, 'go': 41, '': 37, 'csharp': 20, 'sql': 17, ...}`。HTML の無いページで同じ欠陥が残る可能性はある（語の後のタブを手がかりに 92 ページ追加取得済み）。
- 戻せなかった `<br>` のページは HTML の写しを入力の隣（`<name>.html`）に置いた（`$S` は消えうるため）。
- 公開ミラーの pin の標本確認（`tools/guide_mirror_check.py`、raw.githubusercontent.com に HEAD）: 20 件 + 40 件の計 60 件すべて 200
  （azure-docs 37・azure-compute-docs 4・azure-dev-docs 2・entra-docs 2・cloud-adoption-framework 1・dataexplorer-docs 1 ほか。`data/guides/_mirror_check*.txt`）。
- 目視確認の一覧 `data/guides/pages/_manual_review.tsv`（830 行）: `<br>` 未復元 749、tier 2 のページ 70、表があるのに HTML 未取得 7、未取得 4。

出力（durable）: `$Z/data/guides/pages/<skill>/<category>/<name>.md`（+ `.meta.json`、400 行超は `.sections.tsv`、`<br>` 未復元は `.html`）、
索引 `$Z/data/guides/pages/_index.tsv`（URL・入力の絶対パス・git_commit_id・原本リポジトリ・ミラーの blob URL・取得日・行数・fence 数・表・`<br>`・
code_restored・pivot 等）。生の Markdown / HTML は `$S/guides/raw/{md,html}/` に残置（再整形に使う。消えたら再取得）。

## 3. PR 単位（task 3、`tools/guide_ratio.py`・`tools/guide_scope_lines.py`・`tools/guide_units.py`）

brief の方式（GCP の比）:

```text
$ python3 -I $Z/tools/guide_ratio.py <gcp hand> <twin> ...     （$Z/data/guides/gcp-ratio/ratio.txt）
gcp-cli/.../open-in-cloud-shell.md        hand 65 lines  / twin 68 lines   ratio lines 0.956 bytes 0.826
gcp-run/.../static-outbound-ip.md         hand 120 lines / twin 377 lines  ratio lines 0.318 bytes 0.408
gcp-run/.../deploying.md                  hand 166 lines / twin 1281 lines ratio lines 0.130 bytes 0.118
TOTAL hand 351 lines 19820 B / twin 1726 lines 87326 B -> ratio lines 0.203 bytes 0.227
$ python3 -I $Z/tools/guide_units.py $Z $Z/out/guides-units-v3 0.203 0.227 --max-pages 30
skills=34 pages_in_units=15510 units=633 est_lines=961731 est_bytes=73890359 skipped=371 units_over_cap=0
```

**試行で比 0.203 は約 3 倍の過小と分かった**（試行 unit の見積もり 938 行に対し実際 2,796 行。`data/guides/pilot-ratio.txt`: 入力全体に対し 0.618 / 0.667、
ページごとに 0.270〜1.138）。低いページは C# / Java 等の pivot を落としたページだったので、テンプレートの規則で残る部分（`guide_scope_lines.py`:
対象外言語の pivot・タブ・フェンス、画像、Next steps 等を除いた行。PowerShell は Functions の言語の pivot `programming-language-powershell` だけ落とす）を
数えると、ページごとの比は 0.897〜1.427、合計 1.029 行 / 1.123 バイト（`data/guides/pilot-scope-ratio.txt`）。最終版は「残る部分 × 1.0（バイト 1.1）+
1 ページ 12 行 / 900 B」で見積もり、見積もりの根拠が 1 unit だけなので上限の 90% まで詰めた。

```text
$ python3 -I $Z/tools/guide_units.py $Z $Z/out/guides-units-v6 1.0 1.1 --mode scope --max-pages 30 --fill 0.9 --raw-md $S/guides/raw
mode=scope ratio lines=1.0 bytes=1.1 max_pages=30 fill=0.9 cap=3915 lines / 295200 B
skills=34 pages_in_units=15515 units=963 est_lines=3094049 est_bytes=229692407 skipped=375 units_over_cap=0
skipped by reason: {'landing page': 180, 'duplicate': 115, 'not-fetched': 4, 'excluded-tier2': 70, 'duplicate-source': 6}
（同じ条件で --fill 1.0: units=880 est_lines=3093685。$S/units-v6-fill100、data/guides/_units_run_fill100.txt）
$ awk ... out/guides-units-v6/_units.tsv  → avg_lines 3212.93 max_lines 3915 max_bytes 295069 avg_pages 16.1111
行の検査（python）: rows 15515 dup_target 0 rows_over_page_cap 5 oversized_part_flags 5
```

- 上限: 出力 4,350 行 / 328,000 B の 90%（3,915 行 / 295,200 B）と 30 ページ。スキルの最初の unit は LICENSE.md（`out/gen2` の実物。azure-terraform は 448 行 /
  21,963 B）を予約に含める。部分版 SKILL.md の 150 行 / 12,000 B は 4,500 / 340,000 から引き済み。
- 1 ページの上限（1,500 行 / 100,000 B）を超える入力（または見積もり）のページは、見出しの境目で行範囲に割った `part=k/n` 行（比 1.0）。最大は
  `azure-resource-manager/management/security-controls-policy`（7.4MB、81 part）、az の release notes（19）、Service Fabric のスキーマ 2 ページ、azurerm の
  version history 2 ページ等。1 つのフェンスだけで上限を超える 5 行は `oversized-part` の印（エージェントは止めて報告）。
- 版の固定: 版付きページ（monikers が空でない 1,247 行）は `view` 列に版を入れ、`source:` に `?view=` を付ける。Data Explorer は既定の moniker が
  `microsoft-fabric`（Fabric 版）だったため、棚卸しで `?view=azure-data-explorer` を付けて 252 ページを取り直し、整形し直した（本文は既定版と同一で、
  moniker の選択だけが Fabric から Data Explorer に変わる。修正前は 30 ページが Fabric 版のブロックを選んでいた）。
- 総量の比較（いずれも上のコマンドの出力）: GCP 比 0.203 = 961,731 行 / 633 unit（v3）、残る部分 × 1.0 = 3,093,685 行 / 880 unit（90% 詰めなし）、
  最終 v6 = 3,094,049 行 / 963 unit。C# / Java を落とす暫定規則が前提。phase0-B（b 案）のガイド部分 2,120,743 行の約 1.46 倍。機械生成 445 unit
  （`out/units-v2.plan.tsv` の 446 行 − 見出し）と合わせると 1,408 PR で、承認済みの b 案 861 PR を大きく超える。
- 出力: `$Z/out/guides-units-v6/<skill>-<n>.tsv`（列: seq・url・input_path・input_range・sections_index・target_path・category・readme_path・
  readme_action（create / append）・est_lines / est_bytes・clean_lines・scope_lines・fences・go_fences・tier_page・git_commit_id・source_repo・
  mirror_blob_url・updated_at・retrieved・view・h1_source・title_md・toc_title・description（Learn のページ説明、空 0 件）・flags）、`_units.tsv`、
  `_summary.tsv`、`_skipped.tsv`、`ISSUE_TEMPLATE.md`。
- 旧版 `out/guides-units-v1/`〜`v5/` は使わない（v1 長いページの分割なし、v2 flag 表示の不具合、v3 GCP 比、v4 LICENSE の予約なし・PowerShell の誤判定、
  v5 ページ上限超えの行あり）。削除していない。layout.md §6 は `guides-units-v1` を指しているので、所有者（gen 側）に v6 への更新を依頼する。

スキル別の比較は `data/guides/_report_tables.txt`（見積もりのページ・棚卸し・ok・重複・tier 2・fence なし・v3 / v6 の unit 数・v6 の行数）。
合計行: 16,414 / 15,495 / 15,306 / 115 / 70 / 6,746 / 633 / 963 / 3,094,049。ガイドが 0 ページのスキルは 7（azure-ai-search-services・
azure-cosmos-db-nosql・azure-databricks・azure-foundry-models・azure-machine-learning・azure-redis・azure-services-index。tier 2 と索引）。

## 4. issue テンプレートと試行（task 4）

テンプレート: `$Z/out/guides-units-v6/ISSUE_TEMPLATE.md`（原本 `$Z/tools/guide_issue_template.md`、v2）。照合スクリプト: `$Z/tools/guide_check_unit.py`
（出力の各 fence が入力に一字一句あるか、`source:`、Notes の `- Source:` の git_commit_id と日付、Go の fence、ページ上限、README の行）。

試行（unit `azure-functions-host-2`、8 ページ。テンプレート **v1** と修正前の入力（v3 の unit）を general-purpose サブエージェントに渡して
`$S/pilot/` に書かせ、検査は自分で実行した。サブエージェントは git・ネットワークを使っていない。**テンプレート v2 と v6 の unit での通しの試行はしていない**）:

```text
$ python3 -I $Z/tools/guide_check_unit.py $Z/out/guides-units-v3/azure-functions-host-2.tsv $S/pilot          （v1 の入力に対して）
unit=azure-functions-host-2.tsv rows=8 pages_checked=8 findings=0
$ python3 -I $Z/tools/check_skills.py $S/pilot/skills 'azure-functions-host' --require-license --doc-tiers $Z/data/services.tsv --old-names ... --services-assign ...
skills checked: 1 pages: 8 findings: 0
$ npx -y markdownlint-cli2 "skills/azure-functions-host/**/*.md"      （サブエージェントの MD007 修正後）
Summary: 0 issues in 0 files
```

- 出力 2,796 行 / 172,517 B（ページ）、README・SKILL.md（65 行、description 368 字）・LICENSE.md（gen1 の写し）を含め 2,939 行。
- 整形器を直した後の入力で同じ検査をすると、`functions-runtime-1x-legacy.md` の JSON フェンス 6 件が NG になる（試行は改行の潰れた旧入力を写した）。
  検査が欠陥入力のバイト列を強制していた問題（指摘 16）が直ったことの確認になる。
- 検査器の注入試験（`$S/pilot-inject`）: フェンス 1 か所の変更と 1 文の言い換えで
  `NG ...shift-expressjs.md:27: fence not found verbatim ...` と `NG ...: 1 prose line(s) not found verbatim in the inputs`、
  `findings=8 prose_lines_not_found=1`、終了コード 1。散文の照合（`--strict-prose`）は試行の出力で 0 件。
- 試行が網羅していないもの: `part=k/n` の行、tier 3（entra-docs）のページ、スキルの最初の unit（README `create`・LICENSE.md を含む）。
- 試行の指摘 29 件をテンプレート v2 に反映: `source_repo` 列、LICENSE は `out/gen2`（SDK は `_license-only`）、H1 は入力の 1 行目、対象言語の denylist
  （Go・C#・Java・VB・F#・C++ と Functions の言語としての PowerShell）と pivot の残し方・入れ子・pivot 内の Important の扱い、見出しの深さとリスト内の
  ラベル、表の置き場所、コールアウトの範囲、MD007 の再インデントと閉じないバッククォートの扱い（空白だけの変更）、表の復元の Notes の文、
  README の Description は Learn のページ説明、ネストしたタブのラベル欠落、言語選択の残りの文の除去、`authLevel: 'anonymous'` の安全性、距離線の条件。
- 所有者に返す点: layout.md §6 の `guides-units-v1`、LICENSE.md の "Changes" 行（記事間リンクを inline code にしたとあるが、ガイドはリンクを残す）。

## 5. 未決（ユーザー判断）

0. **規模**: v6 でガイドだけ 3,094,049 行・963 PR（機械生成 445 unit と合わせ 1,408 PR）。承認済みの b 案（861 PR）を超える。ガイドを取捨するか（GCP 並み等）、
   規模を承認し直すか。
1. fence なしのページ 6,747（landing を除く ok ページの約 45%）。借用か統合しか無く、量が多い。gcp-architecture と同じ例外（公式ページにコードがある場合だけ）を
   設けるか。
2. C# / Java のコード（pivot・タブ）。決定は Go の除外だけ。テンプレートは暫定で「SDK 対象外のため省き、Notes に明記」。
3. 自動生成に近い一覧ページ（security-controls-policy 系、policy-reference、release notes、version history 等。part 508 行・約 29 万行）を転記するか、索引だけにするか。
4. `/kusto/**`（KQL リファレンス 1,166 ページ、dataexplorer-docs = tier 1）を担当するサービス行が無い。azure-analytics か azure-monitor-insights に入れるか、対象外か。
   `/stream-analytics-query`（122）・`/sql`（99）も同様。
5. `/azure/developer/` の 33 ページ（索引スキルの担当）をどこかのスキルに入れるか。
6. Terraform azurerm provider の docs（1,672 ファイル、decisions.md で MPL-2.0 表示付きで全件転記）はどちらの brief にも担当が無い。
7. 見積もりの比は試行 1 unit（8 ページ）の実測。別の種類（表主体・散文主体）で 2〜3 unit 試行して確かめるか。

## 6. 作成したファイル

- tools: `guide_inventory.py`・`guide_fetch.py`・`guide_clean_page.py`（clean_page.py の写し + 2 修正）・`guide_units.py`・`guide_scope_lines.py`・`guide_ratio.py`・
  `guide_check_unit.py`・`guide_code_parity.py`・`guide_mirror_check.py`・`guide_issue_template.md`（v2）
- data/guides: `<skill>.tsv`（34 スキル + 空の `azure-services-index.tsv`）・`_excluded.tsv`・`_summary.tsv`・`_inventory_run.txt`・`_fetch_log.tsv`・
  `_fetch_md_run.txt`・`_fetch_html_run.txt`・`_clean_run.txt`・`_units_run.txt`・`_report_tables.txt`・`_mirror_check.txt`・`_mirror_check2.txt`・`gcp-ratio/`・
  `pages/`（`_index.tsv`・`_manual_review.tsv`・`_stale_files.txt`）
- out: `guides-units-v6/`（963 unit + `_units.tsv`・`_summary.tsv`・`_skipped.tsv`・`ISSUE_TEMPLATE.md`）、旧版 `guides-units-v1/`〜`v5/`
- data/guides の追加: `pilot-ratio.txt`・`pilot-scope-ratio.txt`・`_code_parity.tsv`・`_code_tab_nohtml_urls.txt`
- 残置（不要なら手動で整理）: `data/guides/pages/` の旧名ファイル 1,991 件（1 回目の整形で語の途中で切れた名前。一覧 `pages/_stale_files.txt`）、
  `data/guides/azure-services-index.tsv`（見出しだけ）、`$S/guides/raw/`・`$S/units-test1/`・`$S/units-test2/`・`$S/gcp-ratio/`・`$S/pilot/`・`$S/pilot-tools/`（サブエージェントの補助）・`$S/pilot-inject/`・`$S/cleantest/`
- **規則違反の申告**: テンプレートの 1 行の修正に `sed -i.bak` を 1 回使った（`tools/guide_issue_template.md`。内容は意図どおり）。その副産物の
  `tools/guide_issue_template.md.bak`（修正前の写し）が残っている。削除していない。
- `$S`・`$Z` の外に書いた一時ファイル: `/tmp/x`・`/tmp/inv.txt`・`/tmp/h`（棚卸しの試行出力と TSV の見出し 1 行）。不要。
- `$S/units-v6-fill100/`（比較用の 90% 詰めなしの unit）。

## 7. 2026-12-02 の決定の反映（unit v7・テンプレート v3・試行 3 件）

### 7.1 棚卸しと取得

- 担当: `/kusto` → azure-monitor-insights、`/stream-analytics-query` → azure-analytics、`/azure/developer/{javascript,python,rust}` → azure-sdk-js /
  -python / -rust、その他の `/azure/developer` → azure-developer-tools（Java / Go の SDK ページは除外）。一覧ページ（`security-controls-policy` /
  `release-notes` / `version-history`）は除外（87 ページ）。`/sql` は「Azure SQL として割り当て済みのページのみ」を、Azure SQL のサービス行
  （docs_path）の配下にあるページと読んだ。`/sql/**` はどのサービス行の配下にも無いので 0 ページで、99 ページは除外のまま（解釈であって確認した事実ではない）。
  `/azure/developer` の Java / Go の SDK ページ 26 は除外した（決定は「それ以外は azure-developer-tools」とも読めるが、C# / Java / Go のコードを外す決定と
  合わせて除外と解釈した。入れるなら棚卸しの 1 行の変更）。

```text
$ python3 -I $Z/tools/guide_inventory.py $Z/data $Z/data/guides
pages=16703 excluded=1606 dup_target=0 max_categories=22
$ python3 -I $Z/tools/guide_fetch.py md ...   md: requested=1290 elapsed=326s rate=3.96/s statuses={200: 1286, -1: 4} throttled=0
$ python3 -I $Z/tools/guide_fetch.py html ... html: requested=1105 elapsed=279s rate=3.97/s statuses={200: 1105} throttled=0
$ python3 -I $Z/tools/guide_fetch.py clean $S/guides/raw $Z/data/guides/pages     （セッション再起動で 1 回止まり、同じ出力先で全件やり直し）
clean: pages=16703 statuses={'ok': 16386, 'duplicate': 121, 'excluded-tier2': 192, 'not-fetched': 4} manual_review=965 br_restored=28036 br_unrestored=6618 code_restored=530
```

- 新しいページの tier（ページの frontmatter の原本リポジトリ）: `/kusto` 1,158 ok は `dataexplorer-docs-pr`（tier 1）。`/azure/developer` 279 ok は
  `azure-dev-docs-pr`（tier 1）。**`/stream-analytics-query` 122 ページは `azure-reference-other-pr`（公開ミラー無し、`data/microsoftdocs_public_repos.tsv` 688 件に無い）
  で tier 2**。転記できないので unit に入らない（azure-analytics の担当のまま、gen 側の docs-index の候補）。

### 7.2 unit v7

```text
$ python3 -I $Z/tools/guide_units.py $Z <out> 1.0 1.1 --mode scope --max-pages 30 --fill 0.9 --raw-md $S/guides/raw
mode=scope ratio lines=1.0 bytes=1.1 max_pages=30 fill=0.9 cap=3915 lines / 295200 B
skills=34 pages_in_units=16387 units=953 est_lines=3142214 est_bytes=222443107 skipped=559 units_over_cap=0
skipped by reason: {'landing page': 183, 'duplicate': 121, 'excluded-tier2': 192, 'not-fetched': 4, 'duplicate-source': 59}
flags: no-code 7063 / dropped-code 1173 / part 363 / oversized-part 5 / tier3 325 / pivots 631 / br-unrestored 805 / tag-check 146; dup targets 0
（最終: LICENSE を gen4 で予約したため est_bytes=222444569）
```

- 最初の生成の後、試行の指摘で印だけを 3 回直した（part 行の `no-code` / `dropped-code` を行範囲で数える、`dropped-code` を検査と同じ判定
  `_has_dropped_code` にする、part 行にも `tier3` / `pivots` / `br-unrestored` を付ける）。毎回 `$S/units-v7-rebuild*` に作り直し、unit のファイルの集合と
  `_summary.tsv` が v7 と同一であることを確かめてから上書きした（詰め方は変わっていない）。`dropped-code` の印と検査の判定の不一致 0 件、tier_page 3 の
  325 行すべてに `tier3`。
- LICENSE.md の予約は `out/gen3`（gen 側が 10:03 に生成）の実物。スキル別の表 `data/guides/_report_tables_v7.txt`
  （`python3 -I $Z/tools/guide_report_tables.py $Z/out/guides-units-v7`）。
- 機械生成と合わせた PR 数は gen 側の `out/units-v3` の unit 数を足して数える（本章では数えていない）。

### 7.3 テンプレート v3 と検査器（layout.md v1.4 に合わせた）

- コードの無いページ: fence を置かず、Notes に `- No official example: ...`（layout.md §5。check_skills.py v1.4 が要求）。検査器は双方向
  （無いのに行が無い / fence があるのに行がある）を NG にする。以前の「check_skills の fence 指摘を外す」ラッパーはやめた。
- C# / Java / Go: フェンス・pivot・タブを外し、外したページだけ Notes に Adapted 形式の 1 行。タグが内容と違うフェンス（C# を `C`、Java を `groovy`。
  入力全体で `c` タグの C# らしいフェンス 152 件）は内容が明らかに C# / Java のときだけ外し、"tagged `<tag>`" と書く（検査器は該当フェンスが実際に
  消えていることを条件に許す）。
- `--check-skills` は check_skills.py をそのまま実行し、tier はページ単位の `data/guides/_page_tiers.tsv`（16,574 URL、
  `python3 -I $Z/tools/guide_page_tiers.py $Z/data/guides/pages/_index.tsv $Z/data/guides/_page_tiers.tsv`。整形をやり直したら作り直す）を渡す。理由: `data/services.tsv`
  に docs_path `/` の行（operator-5g-core、tier 空欄）があり、サービスの接頭辞に入らない URL（`/kusto` の unit 行 1,106）が全部 tier `?` になる。
  check_skills.py が rc≠0 で NG 行を出さない場合も NG にした（fail-closed）。`--allow data/check_allow.tsv` も渡す。さらに、ブランチにある
  カテゴリ README（手書き・機械生成とも）がすべて SKILL.md の対応表から張られているかを見る（check_skills.py は見ない。first の写しに gen3 の
  `cli` / `rest` を足した `$S/combined7` で check_skills.py は `skills checked: 1 pages: 12 findings: 0` だったが、この検査は 2 件の NG を出す）。
- そのほか試行で足した規則: PR 上限の 2 段（ページ等 4,350 / 328,000、SKILL.md 込み 4,500 / 340,000）、Related はブランチにあるページだけ、part の
  冒頭の節見出しの繰り返しと記事冒頭の Warning の Notes への引用、表の置き場所（本文が参照する表はその場に残す）、`br-unrestored` は下限（全セルを
  `.html` と照合）、description は手書き側で 330 字まで（残りは機械生成のキーワード用）。LICENSE / SKILL.md の部品は `out/gen3`。

### 7.4 試行（テンプレート v3、unit v7。general-purpose サブエージェント、git・PR なし、検査は自分で新規に実行）

3 件は 7.3 の最後の修正（タグ誤りの規則・description 330 字・表の置き場所・part の No official example の文）の前のテンプレートで実行した。
split と entra の description は 392 / 391 字で 330 字の予算を超え、split は `C` / `groovy` タグの C# / Java 7 件を残している（当時の規則どおり）。
最終のテンプレートでは split を `$S/pilot7-split2/` でやり直した（7.4.1）。

```text
$ python3 -I $Z/tools/guide_check_unit.py $Z/out/guides-units-v7/<unit>.tsv $S/<dir>/w --strict-prose --check-skills
pilot7-split  azure-communication-services-18: check_skills: rc=0 findings=0 | rows=2 pages_checked=2 findings=0 prose_lines_not_found=0（rc 0）
pilot7-entra  azure-rbac-identity-23:          check_skills: rc=0 findings=0 | rows=8 pages_checked=8 findings=0 prose_lines_not_found=0（rc 0）
pilot7-first  azure-foundry-agents-1:          check_skills: rc=0 findings=0 | rows=2 pages_checked=2 findings=0 prose_lines_not_found=0（rc 0）
$ npx -y markdownlint-cli2 --config $R/.markdownlint.jsonc "skills/**/*.md"   各 w/ で  Linting: 11 files（entra）… Summary: 0 issues（3 件とも rc 0）
残り物の grep（テンプレートの正規表現）: 3 件とも rc=1。LICENSE.md: 3 件とも out/gen3 と cmp 一致
```

| 試行 | 種類 | 出力（LICENSE 除く） | 見積もり |
| --- | --- | --- | --- |
| pilot7-split | 長いページの part 2/5・3/5（C# / Java のコードあり） | 1,355 行 / 62,767 B（SKILL.md 48 行を含む） | 1,761 行 |
| pilot7-entra | tier 3（entra-docs）8 ページ、part 3/3、`<br>` 復元、コード無し 4 | 2,425 行 / 193,737 B（SKILL.md 44 行を含む） | 2,332 行 |
| pilot7-first | スキルの最初の unit（LICENSE.md の写し + 部分版 SKILL.md） | 394 行 / 34,756 B（SKILL.md 51 行を含む） | 401 行 |

#### 7.4.1 split の再試行（最終のテンプレート、`$S/pilot7-split2/`、前の試行の出力は読ませていない）

```text
$ python3 -I $Z/tools/guide_check_unit.py $Z/out/guides-units-v7/azure-communication-services-18.tsv $S/pilot7-split2/w --strict-prose --check-skills
check_skills: rc=0 findings=0
unit=azure-communication-services-18.tsv rows=2 pages_checked=2 findings=0 prose_lines_not_found=0     （rc 0）
$ npx -y markdownlint-cli2 --config $R/.markdownlint.jsonc "skills/**/*.md"   Linting: 5 files / Summary: 0 issues（rc 0）
残り物の grep rc=1。出力（LICENSE 除く）1,066 行 / 54,225 B（見積もり 1,761 行）。description 319 字（予算 330）
```

- タグ誤り: `java` 18 件と `groovy` 1 件（Java）、`C` 6 件（C#）を外し、Adapted 行に "tagged `C`" / "tagged `groovy`" と書いた。`C` タグの XAML 1 件と
  タグ無しの Podfile 1 件は残した。この結果を受けて unit に `tag-check=N`（範囲内の `C` / `groovy` タグのフェンス数。v7 全体で 146 行・564 フェンス、
  この unit は part 2 = 1、part 3 = 7 で手作業の判定と一致）を足した。
- 残る曖昧さ（エージェントの報告）: 外したコードを導く完全な文は残る（短いラベル行だけ外す）、画像だけの表は表ごと外した、part が pivot の途中から
  始まるときは pivot 名の見出しを補った、Version / OS の Notes 行は任意。

- part 行の見積もりは入力の行範囲 × 1.0 なので、外すコードの多い part は過大（891 → 430 行）。安全側のため v7 はこのまま。全ページの行の見積もり（scope）は
  entra 2,332 → ページ 2,369 行、first 401 → 343 行で上限内。
- 検査器の注入試験（`$S/mut7/`、entra の写しを 1 か所ずつ壊す）: No official example 行の削除・fence のあるページへの追加・`csharp` フェンスの挿入・
  tier 3 の License 行の削除・LICENSE.md の移動・根拠の無い tagged 行の 6 件すべて rc=1。split の写しで `C` タグの C# フェンスを外し tagged 行を書くと rc=0。
- first unit と機械生成の SKILL.md（`out/gen3/azure-foundry-agents/SKILL.md`）: 見出し（ディレクトリ構成・探索手順・タスク → カテゴリ → README・対象外・
  出典とライセンス）と表の形を揃え、対象外は verbatim で写した。gen3 に無い「他スキルとの使い分け」を足した。後続の機械生成の unit が直す点: ツリーと
  対応表への `cli` / `rest` の追加、探索手順の REST / az の文、出典節への追記、「部分版」の文言、description への追記（手書き側は 316 字に抑えた）。

### 7.5 未決・所有者への連絡

- `data/services.tsv` の docs_path `/` の行（operator-5g-core、tier 空欄）: check_skills.py を `--doc-tiers data/services.tsv` で実行すると、`/kusto` 等の tier 1
  ページが tier `?` として NG になる（所有者は gen 側）。
- layout.md §6（v1.5）は手書きの unit を `guides-units-v6` と書いている。現行は v7（953 unit）。
- layout.md v1.5 で生成物の現行が `out/gen4` / `out/units-v4` になった。テンプレートと guide_units.py の LICENSE の予約を gen4 にした（LICENSE.md は
  41 件とも gen3 から変わったが差は各 43 B の文言で、unit の構成は不変。最初の unit の見積もり +43 B、最大 295,124 B ≤ 295,200）。試行の LICENSE.md は
  gen3 の写しのまま。
- gen3 の SKILL.md に「他スキルとの使い分け」節が無い（テンプレートは要求する）。どちらに揃えるか。
- azure-foundry-agents の手書きガイドは Agent Grid の 2 ページだけ（ネットワーク セキュリティ製品で、ページは Foundry hosted agents を未対応と書く。
  `assign.tsv` は confirm のまま）。担当の確認が要る。
- 自動生成に近い一覧の候補（決定の 3 パターンに当たらない）: `/policy-reference` 33 ページ（組み込みポリシー定義の一覧、unit 行 43・見積もり 2,901 行 /
  1,574,538 B）、`guest-configuration-baseline*` 6 ページ（12 行、698,212 B）、`azure-sdk-library-package-index` 3 ページ（10 行、764,042 B）、
  `azure-monitor/reference/tables-features`（4 行、344,080 B）。除外するなら `LIST_PAGE` に足して v8 を作る。
- タグの誤りの C# / Java（約 150 件）を外すと、LICENSE.md の "code samples in C#, Java and Go were left out" と整合する。外さずに残すなら LICENSE の文が
  不正確になる（テンプレートは外す側にした）。
- `oversized-part` の 5 行（1 つのフェンスがページ上限を超える）はエージェントが止めて報告する。扱いの決定が要る。
- 検査器は `<br>` の欠落を検出できない（比較で取り除く）。entra の試行では印の数（1）より多い欠落（5）をエージェントが HTML と照合して見つけた。

### 7.6 削除候補（削除していない）

- `$S`・`$Z` の外: `/tmp/x`・`/tmp/inv.txt`・`/tmp/h`（棚卸しの試行の出力と TSV の見出し）。
- `$Z/tools/guide_issue_template.md.bak`（`sed -i.bak` の副産物、修正前のテンプレート）。
- `$Z/data/guides/pages/` の旧名ファイル 1,991 件（一覧 `pages/_stale_files.txt`）、`$Z/data/guides/azure-services-index.tsv`（見出しだけ）。
- 旧版 `$Z/out/guides-units-v1/`〜`v6/`（各 13〜18 MB）。
- scratchpad: `$S/pilot7-part/`（選び直す前の試行の置き場、未使用）、`$S/units-v7-rebuild/`・`-rebuild2/`・`-rebuild3/`、`$S/mut7/`、`$S/smoke-v6pilot.txt`、
  ほか 6 章の一覧。
- `$Z/data/guides/pages/` で現行の `_index.tsv` が参照しないファイルは 3,775 件（`.md` 1,742・`.meta.json` 1,742・`.sections.tsv` 223・`.html` 68。
  旧 1,991 件を含む。一覧 `pages/_stale_files_v7.txt`。除外した一覧ページや担当の変わったページの整形結果）。
- scratchpad の追加: `$S/combined7/`・`$S/combined7-check.txt`・`$S/page_tiers_check.tsv`・`$S/report_check.txt`。
- 残すもの: `$Z/data/guides/_page_tiers.tsv`（検査器が使う）、`_report_tables_v7.txt`、`pages/_stale_files_v7.txt`。

## 8. unit v8（decisions.md「コーディネーター決定（guides-units-v7 の未決点）」の反映）

### 8.1 変更

- 除外の追加（`guide_inventory.py` の `LIST_PAGE_V8`）: `/policy-reference`、`guest-configuration-baseline*`、`azure-sdk-library-package-index`。
  一覧ページの除外は 87 → 129（+42）。`tables-features` は残す（生成の印なし: 本文に generator の記述が無く、`page_type: conceptual`、
  原本は `azure-monitor-docs-pr` の手書きの記事）。
- Agent Grid: ページ自身のメタデータは `ms.service: azure`（汎用、subservice なし）、TOC は `/azure/agent-grid/toc.json`（Foundry の外）、本文の
  冒頭は "Azure Agent Grid is a network security capability that protects AI agents ..."。`OWNER_OVERRIDE` で azure-networking の
  `other-services` に移した（unit `azure-networking-79`）。**azure-foundry-agents の手書きガイドは 0 ページになり、機械生成のみのスキル**。
  machine 側の `assign.tsv`（providers / az / sdk の担当 azure-foundry-agents）は変えていない（gen 側の所有）。
- oversized-part: フェンスを分割・省略せず 1 ページに載せる。テンプレートの「止めて報告」をやめ、検査器は oversized-part の行で、最大の
  フェンスを除いた残りがページの目安内のときだけ 1,500 行超を許す。unit の合計（ページ + README の行 + 最初の unit の LICENSE.md）が
  4,350 行 / 328,000 B を超えたら NG（`unit total` 行を出す）。
- v7 の棚卸しの写しを `data/guides/inv-v7/` に取ってから棚卸しをやり直し、整形は新しい置き場 `data/guides/pages-v8/` に全件やり直した
  （v7 の `pages/` は不変）。`guide_units.py --index`、ページ単位の tier の表は `out/guides-units-v8/_page_tiers.tsv`（検査器は unit の隣の表を優先）。
- layout.md は v1.6 で生成物の現行が `out/gen5`。gen5 の LICENSE.md 41 件は gen4 と同一（cmp）。テンプレートと LICENSE の予約の参照を gen5 にした。
  v1.6 で services.tsv の operator-5g-core の docs_path が直り、`check_skills.py --doc-tiers data/services.tsv` でも試行 2 件は findings 0。

```text
$ python3 -I $Z/tools/guide_inventory.py $Z/data $Z/data/guides
pages=16661 excluded=1648 dup_target=0 max_categories=22   （excluded: near-generated list page=129）
$ python3 -I $Z/tools/guide_fetch.py clean $S/guides/raw $Z/data/guides/pages-v8
clean: pages=16661 statuses={'ok': 16344, 'duplicate': 121, 'excluded-tier2': 192, 'not-fetched': 4} manual_review=960 br_restored=23715 br_unrestored=4639 code_restored=530
$ python3 -I $Z/tools/guide_units.py $Z $Z/out/guides-units-v8 1.0 1.1 --mode scope --max-pages 30 --fill 0.9 --raw-md $S/guides/raw --index $Z/data/guides/pages-v8/_index.tsv
skills=33 pages_in_units=16322 units=942 est_lines=3135131 est_bytes=219390229 skipped=559 units_over_cap=0
TOTAL（_report_tables_v8.txt）: rows 16322 / no-code 6999 / dropped-code 1173 / tier3 325 / part 331 / oversized-part 5; dup targets 0
```

- v7 → v8 の unit 数の変化: governance-cost 36 → 33、monitor-insights 97 → 95、sdk-js 4 → 3、sdk-python 6 → 5、app-service-swa 23 → 22、
  service-bus-events 37 → 36、virtual-machines 73 → 72、foundry-agents 1 → 0。他は unit 数同じ（ページ数は policy-reference の分だけ減）。合計 953 → 942。
- oversized-part の 5 行の unit の見積もり: 3,051〜3,836 行（上限 4,350 内）。
- `br_restored` / `br_unrestored` が v7 より少ないのは、除外した一覧ページ（policy-reference 等）の表の分。

### 8.2 試行（最終テンプレート、`out/gen4` の LICENSE.md（= gen5）、前の試行の出力は読ませていない）

```text
$ python3 -I $Z/tools/guide_check_unit.py $Z/out/guides-units-v8/<unit>.tsv $S/<dir>/w --strict-prose --check-skills
pilot8-entra azure-rbac-identity-23 : check_skills rc=0 findings=0 | unit total 2357 lines / 189040 B | rows=8 pages_checked=8 findings=0（rc 0）
pilot8-first azure-sql-relational-1 : check_skills rc=0 findings=0 | unit total 2712 lines / 258861 B | rows=18 pages_checked=18 findings=0（rc 0）
markdownlint-cli2（リポジトリの .markdownlint.jsonc）: Linting 11 files / 21 files, Summary: 0 issues（rc 0）。残り物の grep rc=1。LICENSE.md = gen5（cmp）
check_skills.py --doc-tiers data/services.tsv（回避策なし）: pages 8 / 18, findings 0
```

- description: entra 329 字、first 307 字（予算 330）。first の SKILL.md は gen5 の見出し（他スキルとの使い分けを含む）に揃え、対象外を verbatim で写した。
- 注入試験（`$S/mut8v/`、v8 の試行の写しを 1 か所ずつ壊す）: No official example 行の削除・fence のあるページへの追加・`csharp` フェンス・tier 3 の
  License 行の削除・LICENSE.md の移動・根拠の無い除外行・除外行の削除・フェンスの改変・文の言い換え・SKILL.md の対応表の行の削除・README の行の
  削除の 11 件すべて rc=1。oversized の試験（`$S/mut8/`）: 印あり 1 フェンス超過は許可（rc 0）、印なしは NG、残りが 1,500 行超は NG、unit 合計 5,015 行は NG。
- エージェントの報告で残る曖昧さ: 表のリード文の扱いと「見出しを両方に置かない」の両立、HTML の無いページのコールアウトの終わり、
  `br-unrestored` の印の無いページにも欠落がある（first の single-database-scale。Notes に比較の行を置いた）、"Applies to" 行は画像入りのため省いて Notes に。
- first の試行のエージェントが探索のコマンドで 1 回 `cd /tmp` を実行した（失敗し、書き込みなし）。

### 8.3 残り

- gen 側へ: §6 の手書き unit の版は v1.6 で「固定せず書く」になった。現行は v8。
- azure-foundry-agents はガイド 0 ページ（機械生成のみ）。Agent Grid の machine 側（`assign.tsv` の providers / az / sdk）を azure-networking に移すかは gen 側の判断。
- 削除候補（削除していない）: 7.6 の一覧に加え、`$Z/data/guides/azure-foundry-agents.tsv`（09:11 の旧棚卸し、`_summary.tsv` に無いので読まれない）、
  `$Z/out/guides-units-v7/`、`$Z/data/guides/pages/`（v7 の整形、v8 は `pages-v8/`）、scratchpad の `mut8/`・`mut8v/`・`pilot8-*/stage` 等。
