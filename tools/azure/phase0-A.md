# Azure Phase 0 — part A（docs 側の実測、2026-12-02）

担当: 計画 `_/local-plans/azure-skills.md` Phase 0 の 1（取得方式）・2（混入物）・3（長いページ）・4（サービス棚卸しと割り当て）・
6（退役）・7（命名衝突）・13（三ツール導入確認）。
変数: `R=/Users/nancy/fandhe/agent-skills/agent-reference-skills`、`Z=$R/_/tools/azure`、
`S=/private/tmp/claude-501/-Users-nancy-fandhe-agent-skills-agent-reference-skills/740f948b-85e0-476a-8ffa-f11b2e9ffd31/scratchpad/azure`。
数値はすべて下記コマンドの出力からの転記。UA は全リクエストで `Mozilla/5.0 (docs-research)`。取得は en-us のみ（`a_fetch.py` は
learn.microsoft.com の en-us 以外の URL を拒否する）。Azure API・`az login`・認証情報は使っていない。ファイル削除なし、`sed -i` なし。

## 結論の要約

| 項目 | 結論 |
| --- | --- |
| 1 取得方式 | **`Accept: text/markdown` ヘッダーで en-us ページを `curl`（`a_fetch.py md`）**。28 ページ全件 `text/markdown; charset=utf-8`。`?accept=text/markdown` クエリも同じ本文（27/28 バイト一致、残り 1 件は版リンクにクエリが混入）。`llms.txt` は無い（404）。toc.json は docset ごと（`toc_rel`）|
| 1 欠陥 | (a) 表セル内の `<br>` が区切り無しで連結（例 `minLength: 3maxLength: 24`。最初の計測で 6/28 ページ・70 セル以上、HTML 側の `<br>` 入りセルは 439）、(b) `lang-go` のコードは改行が落ちて行が結合（18/18 ブロック、`//` コメントが後続コードを飲み込む。Rust 23 ブロックは全件一致）、(c) H1 は記事の `<h1>` でなく `<title>`（18/28 で不一致）、(d) Document Intelligence 等は `?view=` を変えても全版の `::: moniker` ブロック入りで返る、(e) コールアウトの終わりの印が無い（HTML で 2 段落以上・リスト・コードを含むものが 80 件中 8 件）。(a) は `clean_page.py --html` で 215 か所を戻せたが **7 か所は戻せない**（部分的に復元可）、(c) は `--html` で復元可、(b) は Go が SDK 対象外なので Go 例は転記しない、(e) は HTML 版で範囲を確認 |
| 1 並列度 | 1→2→4→8 並列。learn.microsoft.com へ 970 リクエスト（200: 912 / 404: 58）で **429 / 503 は 0 件**（閾値未到達。別に raw.githubusercontent.com 308 件も 0 件）。8 並列で 5.42 req/s。長い待ち（27〜38 秒）は azure.microsoft.com 等 learn 外への転送先で、learn の制限ではない。**安全並列度 4 を提案**（8 は実測で可） |
| 2 除去 | `clean_page.py` 作成。30 ページで 29,569 → 27,799 行（タブ群の終わりは `<!-- tabs-end -->` で残す）。フェンス数・表区切り行数・Important/Warning/Caution 数の不変条件を自己検査（全件 rc=0） |
| 3 長いページ | **サーバー側の切断は無い**（REST Create 412,526 B、`az storage account` 149,467 B を `curl` 1 回で全取得）。100K 字の切断は WebFetch の制限。手順: `clean_page.py` → `split_sections.py`（フェンス内とタブ見出しを除いた `##`/`###` の行範囲索引）→ researcher は Read の offset/limit。Read は 8,399 字の 1 行を切らずに返した |
| 4 棚卸し | ハブ 184 カード（公開ミラー index.yml とライブの差 0）＋ パンくず TOC ＋ 公開 `azure-docs/articles` 148 dir ＋ 計画のツール系 15 docset → **376 行**（キー = 転送後の docs パス、重複 0）。ハブ 184 カードは外部リンクの Visual Studio Code 1 枚を除き全件どれかの行に載る。状態: GA 279 / preview 1 / partial-retiring 2 / retiring 13 / deprecated 2 / retired 56 / dead-link 23 |
| 4 割り当て | サービス: 計画スキル 170 / 新設提案 54 / OUT 152、**孤児 0・重複 0**。REST provider（B の 588 行）: 計画 271 / 新設 139 / OUT 178、孤児 0。`az`（B の 290 群）: 計画 8,099 / 新設 2,393 / OUT 3,833 コマンド、孤児 0。SDK（B の 972）: 孤児 0。RBAC provider（B の 170 行）: 割り当て 107 / OUT 45 / B 側の見出し混入 18、孤児 0。サービスと REST の食い違い: 10 件（全件理由つきの意図した分割）、説明の無い食い違い 0 |
| 6 退役 | 公式文を引用したサービス 20 件（5 章の表）。転送による退役判定 54 行（`/previous-versions/` 45・learn 外 7・ルート 2）＋ 公式文による退役 2 行（App Center・Data Manager for Agriculture）＋ deprecated 2 行。提案: 退役済み・deprecated → OUT、退役告知あり → **索引のみ**（13 行）、部分退役（ACS）→ 収録 + Notes |
| 7 命名 | 計画 27 名 + 新設提案 14 名 = 41 名で**完全一致の衝突 0**（公式 213 名・組み込み 8 ID・本リポジトリ 191 スキル）。前方一致の近接 3 件 |
| 13 導入確認 | **AWS と同じ結果**（npx skills add → Codex 0.170.0 / OpenCode v2.2.7 で認識、`--list` 191 件）。ただし OpenCode `/api/skill` は起動直後に部分リストを返す競合があり、対象 ID が出るまでポーリングが要る |
| ライセンス（B の結果との接続） | `services.tsv` に原本リポジトリと tier を付けた（tier 3 は B の `doc_sources.tsv` の判定を優先）: 割り当て先が OUT 以外の 224 行のうち tier 1 175・tier 2（公開ミラー無し）45・tier 3（entra-docs、LICENSE と README の食い違い）3・不明 1 |

## 1. 取得方式（item 1）

### 1.1 Markdown 交渉

```text
$ curl -sS -A 'Mozilla/5.0 (docs-research)' -D h_plain.txt  -o b_plain  .../en-us/azure/storage/common/storage-account-overview
HTTP/2 200 / content-type: text/html / 83950 b_plain
$ ... -o b_query  '...?accept=text/markdown'      → content-type: text/markdown; charset=utf-8 / content-length: 32375
$ ... -H 'Accept: text/markdown' -o b_header ...  → content-type: text/markdown; charset=utf-8 / content-length: 32375
$ cmp b_query b_header && echo IDENTICAL → IDENTICAL
```

標本 28 ページ（14 docset: storage / functions / bicep・ARM / AKS / Cosmos DB / Key Vault / App Service / Container Apps / Service Bus /
Monitor / Foundry / RBAC / Entra MI / VNet / Policy / ARM templates ref / Azure SQL / T-SQL / REST×2 / az×2 / JS SDK ref / Python SDK ref /
JS 認証ガイド）:

```text
$ python3 -I $Z/tools/a_fetch.py $S/sample/urls.txt $S/sample/md 1 1.0 $Z/data/a_fetch_log.tsv md
requested=28 of 28 mode=md parallel=1 interval=1.0 elapsed=28.1s rate=1.00/s statuses={200: 28}
$ python3 -I $Z/tools/a_fetch.py $S/sample/urls.txt $S/sample/html 1 1.0 $Z/data/a_fetch_log.tsv html   → statuses={200: 28}
$ python3 -I $Z/tools/a_fetch.py $S/sample/urls.txt $S/sample/mdq 2 0.5 $Z/data/a_fetch_log.tsv mdq   → statuses={200: 28}
identical=27 differ=1   （cli/azure/group: 版リンク 1 行に `&accept=text/markdown` が付く差のみ）
```

Markdown 本文の特徴: 先頭に約 55 行の YAML フロントマター（`git_commit_id` / `updated_at` / `original_content_git_url` / `source_path` /
`monikers` / `toc_rel` 等）、ナビ・パンくず・フィードバック・JSON-LD は無い（`a_scan_noise.py` で 0 件）。
`llms.txt`: `https://learn.microsoft.com/llms.txt` → 302 → `/en-us/llms.txt` 404、`/en-us/azure/llms.txt` 404。

### 1.2 HTML との構造比較（`a_md_html_parity.py` / `a_code_parity.py`、28 ページ）

```text
$ python3 -I $Z/tools/a_md_html_parity.py $S/sample/md $S/sample/html $Z/data/a_md_html_parity.tsv
tables  md=764 html=765 mismatch_pages=1      tabs md=240 html=240 mismatch_pages=0
pre     md=568 html=570 mismatch_pages=1      note 46/46  tip 6/6  important 23/23  warning 4/4  caution 1/1
h2      md=261 html=351 （HTML 側は In this article / Feedback / Additional resources の枠 h2 が各ページ +3〜4）
pivot   md=195 html=98  （md は `::: zone pivot` と `::: zone-end` の 2 行、HTML は data-pivot 1 個 → 対応）
$ python3 -I $Z/tools/a_code_parity.py $S/sample/md $S/sample/html $Z/data/a_code_parity.tsv
pages=28 md_blocks=568 html_blocks=570 text_equal=568 lines_equal=531 collapsed=37 nonblank_merged=18 pages_with_merged=2
```

- 表 1 件差（REST Create）: HTML のヘッダー無し表 1 件が Markdown では別の表形（見出し行 `NfsV3AccountCreate`）になる。原因は未特定、内容は残る。
- `<pre>` 2 件差（JS SDK）: HTML ではメソッド概要表のセル内にあるコード 2 件が、Markdown では表セル内の ```` ```ts<br>...``` ```` になる（フェンスではない）。
- コード 37 件の行数差: 19 件は連続空行の 1 行化（無害）、**18 件は非空行の結合**で、全件 `lang-go`（REST Create 17・Blob trigger 1）。
  タブ文字を含む非 Go ブロックは 0 件。例（REST Create の Go、1 行 8,399 字）: `...if err != nil {	log.Fatalf(...)}ctx := ...// You could use response here..._ = res// If the HTTP response...` —
  `//` コメントが後続コードを飲み込むため**意味が変わる**。Go は SDK 対象外なので Go の例は転記しない（必要なら HTML 版から取る）。
- 表セル内 `<br>` の消失: HTML の `<br>` 入りセルは 439。最初の照合（`<br>` の前後断片の単純連結）で連結を確認できたのが 6 ページ・70 セル
  （ARM template reference 60、REST Create 4 等）で、これは**下限**（`^2^` 等の脚注やリンクが挟まると単純照合では見つからない）。
  例 `string <br>minLength: 3maxLength: 24pattern: ^[a-z0-9]+$`、`'BlobStorage''BlockBlobStorage''FileStorage'...`、`LRSZRS^2^`。
  `clean_page.py --html` の復元結果は 2 章（戻せない箇所が残る）。
- Rust: `/azure/developer/rust/sdk/{use-crates,azure-core-types,authentication/local-development-dev-accounts}` の 3 ページで
  `a_code_parity.py` → `pages=3 md_blocks=23 html_blocks=23 text_equal=23 lines_equal=23 collapsed=0 nonblank_merged=0`（```` ```rust ```` 13 ブロック含む）。
- コールアウトの範囲: HTML の `div.NOTE` 等 80 件中 8 件が 2 段落以上・リスト・コードを含む（`a_md_html_parity` 標本）。Markdown にはラベル行だけで
  終わりの印が無いため範囲が曖昧（例: storage-account-overview の Important の直後の段落 "Within a single subscription ..." は HTML では callout の外）。
- H1: Markdown の H1 は HTML の `<title>`（`... - Azure Storage | Microsoft Learn`）。`| Microsoft Learn` を除いても記事 `<h1>` と一致するのは 10/28。
- 版付き docset（moniker）: `machine-learning` は `?view=azureml-api-1/2` で別本文（git_commit_id も別）、`?view` 省略 = 既定版（`cmp` 一致）。
  **Document Intelligence は `?view=doc-intel-4.0.0` と `3.1.0` でバイト一致**し、本文に `::: moniker range="doc-intel-4.0.0"` 等が 28 行入る。
  → 版付きページは URL に `?view=` を明示し、さらに `clean_page.py --moniker <名前>` で選ぶ。

### 1.3 代替案: 公開ミラーの原本（tier 1 のみ）

B の確認どおり公開ミラー（MicrosoftDocs/azure-docs、CC-BY-4.0）の SHA = Learn の `git_commit_id`。5 ページの原本を
`raw.githubusercontent.com/MicrosoftDocs/azure-docs/<git_commit_id>/<source_path>` で取得（全件 200）して比較:

| ページ | 原本行 | Learn md 行 | `[!INCLUDE` | `:::code` 参照 | フェンス（原本 / md） |
| --- | --- | --- | --- | --- | --- |
| functions-bindings-storage-blob-trigger | 719 | 990 | 11 | 5 | 44 / 62 |
| bicep/deploy-cli | 241 | 289 | 1 | 0 | 36 / 36 |
| service-bus-messaging-overview | 177 | 230 | 1 | 0 | 0 / 0 |
| storage-account-create | 632 | 741 | 4 | 4 | 58 / 76 |
| storage-account-overview | 275 | 349 | 2 | 0 | 0 / 0 |

原本は INCLUDE 19 件・外部コード参照 9 件が未解決で、そのままでは不完全（Learn md はこれらを展開済み）。
**提案: 転記の一次単位は Learn md（Accept ヘッダー）**、原本ミラーは tier 1 の pin（SHA）と照合・`<br>` / H1 の検証用に使う。
H1 と表セル `<br>` は `clean_page.py --html` で HTML 版から復元する（HTML も取ると取得量は約 2 倍。対象は表のあるページと H1 が要るページに限る案も可）。

### 1.4 レート（1 → 2 → 4 → 8 並列）

```text
$ a_fetch.py s1.txt md 1 1.0     → requested=40  rate=1.00/s statuses={200: 40}
$ a_fetch.py s2.txt md 2 0.5     → requested=80  rate=1.98/s statuses={200: 80}
$ a_fetch.py s3.txt md 4 0.25    → requested=120 rate=1.77/s statuses={200: 118, 404: 2}   （遅い応答 1 件 27.48s が律速）
$ a_fetch.py s4.txt md 8 0.125   → requested=149 rate=5.42/s statuses={200: 123, 404: 26}
$ a_fetch.py urls.txt json 8 0.125 (toc.json) → requested=301 rate=3.97/s statuses={200: 281, 404: 20}
全ログ集計（ホスト別）: learn.microsoft.com 970（200: 912 / 404: 58）throttled 0、raw.githubusercontent.com 308（200）throttled 0、
            aka.ms 2・support.microsoft.com 2・azure.microsoft.com 3・github.com 1・visualstudio.microsoft.com 1（転送先）throttled 0
最遅: .../azure/blockchain/service/ 27.48s、.../blockchain/workbench/ 26.45s（いずれも azure.microsoft.com へ転送）、
      azure.microsoft.com/.../toc.json 37.77s / 36.92s（learn 外）
```

retry-after ヘッダーは全件空。閾値は未到達。**提案: 既定 4 並列（`a_fetch.py ... 4 0.25`）、大量取得は 8 並列可**。429/503 を 1 件受けたら `a_fetch.py` が投入を止めて exit 3。

### 1.5 toc.json

`toc.json` は docset 単位で、ページのフロントマター `toc_rel` から決まる（`/en-us/azure/storage/toc.json` は 404、Storage は
`/en-us/azure/storage/blobs/toc.json` 200）。着地ページが Hub / Landing で `toc_rel` を持たない場合は「ディレクトリ + toc.json」→ 404 なら
最初の子記事の `toc_rel`（`a_toc_override.tsv` の 7 件）。`/azure/bread/toc.json` は /azure/ 配下 docset の木（310 ノード、古いリンクを含む）。

## 2. 混入物と `clean_page.py`（item 2）

`a_scan_noise.py`（フェンス内は数えない）の結果、30 ページ（標本 28 + moniker 2）:

| パターン | 前 | 後 | 例 / 扱い |
| --- | --- | --- | --- |
| frontmatter_lines | 1643 | 0 | 本文から外し `<out>.meta.json` に pin を保存 |
| h1_learn_suffix | 24 | 0 | `# ... - Azure Storage \| Microsoft Learn` → 接尾辞除去（`--html` で記事 h1 に置換） |
| tab_heading / tab 群の `---` | 255 / 89 | 0 / 0 | `# [Portal](#tab/azure-portal)` → `**Portal**`、閉じの `---` 行を `<!-- tabs-end -->` に（89 個、群の境界を保つ） |
| zone pivot 開始 / 終了 | 97 / 98 | 0 / 0 | `--pivot X` で選択、無指定はマーカーを `<!-- pivot: x -->` に（WARN） |
| moniker 開始 / 終了 | 14 / 14 | 0 / 0 | `--moniker X` で選択、無指定は `<!-- moniker: x -->`（WARN） |
| Note / Tip / Important / Warning / Caution（単独行ラベル） | 49 / 9 / 28 / 7 / 1 | 0 | `**Note**` 等に。`--drop-notes` で Note / Tip のラベルと直後の 1 段落を除去（複数段落のコールアウトは 2 段落目以降が残るので HTML で範囲確認）。Important / Warning / Caution は常に残す |
| `## Other Supported Versions`（az / SDK / ML の版リンク） | 6 | 0 | 節ごと削除 |
| `accept=text/markdown` 入りリンク | 43 | 0 | クエリ除去（多くは上の節ごと消える） |
| Global Parameters ラベル（az） | 22 | 0 | `**Global Parameters**`。`--dedupe-global-params` で 2 個目以降の節を削除 |
| 相対リンク / `/en-us/` リンク | 1661 / 355 | 0 / 0 | canonicalUrl 基準で絶対 URL 化（`[![..](img)](media/x.png)` の入れ子も） |
| image | 414 | 414 | 残す（URL は絶対化）。転記時に落とすかは運用で決める |
| `\_` / `^1^` / `<br>` / HTML 実体参照 | 264 / 24 / 101 / 166 | 同数 | 残す。実体参照はコード内 0 件（インラインコード内 0・フェンス内 0）で描画上正しい |
| "In this article"（本文中の語） | 12 | 12 | 本文の文（ナビではない）。残す |
| feedback / additional resources / JSON-LD / nbsp | 0 | 0 | 元から無い |
| zero_width | 1 | 0 | 削除 |
| `[!NOTE]` 等の DocFX 原文記法 | 0 | 0 | Learn md には無い（原本ミラーにはある） |

```text
$ for f in in/*.md; do python3 -I $Z/tools/clean_page.py "$f" "out/$b" 2>>stats.txt || echo "rc=$? $b"; done   → 失敗 0
$ wc -l in/*.md | tail -1 → 29569 total ;  wc -l out/*.md | tail -1 → 27799 total
例: storage-account-create  lines 742->678 fences 38->38 seps 7->7 tabs=28 tab_ends=4 labels=4 links=110 h1=1
    az storage account（--dedupe-global-params） lines 4208->3575 fences 42->42 seps 356->304 global_params_dropped=13 dropped_seps=52
    doc-intel（--moniker doc-intel-4.0.0）        lines 586->407 seps 42->36 moniker_blocks_dropped=9 dropped_seps=6
    blob trigger（--pivot programming-language-python） lines 991->311 fences 31->8 pivot_blocks_dropped=18 dropped_fences=23
    ARM template ref（--html） br_restored=183 br_already_separated=9 ;  REST Create（--html） br_restored=5 → `minLength: 3<br>maxLength: 24<br>pattern` を確認
    storage-account-overview（--drop-notes --html） notes_dropped=2 br_restored=4 → `LRS<br>ZRS` 3 か所
28 ページ全部に --html（clean_page_stats_html.txt）→ {'restored': 215, 'unrestored': 7, 'already_separated': 48}
    unrestored の内訳: functions-bindings-storage-blob-trigger 4、storage-account-create 2、azure-services-resource-providers 1
    already_separated は「連結箇所が無く、両断片が別の形で本文にある」もので、元から失われていないと推定（厳密な判定ではない）
異常系: 同一パス → `refuse: in-place edit` rc=1、HTML 入力 → `ERROR html-not-markdown` rc=2、en-us 以外の locale → rc=2（コード上）
```

除去前後の実物: `$Z/evidence-A/storage-account-create.before.md` / `.after.md` / `.after.md.meta.json`、統計 `clean_page_stats_default.txt`、
スキャン `noise_scan_before.tsv` / `noise_scan_after.tsv`。

`<br>` 復元の方式: HTML の `<td>` 内 `<br>` の前後断片（`<sup>x</sup>` → `^x^`、`<code>` → `` ` `` に寄せた平文）の末尾 12 字と先頭 8 字で、
Markdown の表行のうち区切り無しで連結された箇所を探し、間にリンクの `](url)`・`**`・`^2^` 等が挟まってもよい形で `<br>` を差し込む。
同じ値の表が複数あるため 1 セル 1 か所ずつ戻す。**戻せない 7 か所があるので、表セルの `<br>` 消失は「部分的に復元可能」**とし、
`--html` 使用時は `br_unrestored` が 0 でないページを HTML 版と目視照合する。

**B への申し送り**: `check_skills.py` の残存検査に `::: zone` / `::: moniker` / `#tab/` / `<!-- pivot:` / `<!-- moniker:` / `<!-- end -->` /
`<!-- tabs-end -->` / `| Microsoft Learn` / `accept=text/markdown` を入れること（計画の grep は moniker と `#tab/` だけ）。

## 3. 長いページ（item 3）

```text
REST Storage Accounts - Create: a_fetch_log 200 text/markdown 412526 B 1.37s（切断なし）
az storage account:             a_fetch_log 200 text/markdown 149467 B 0.39s（切断なし）
$ python3 -I $Z/tools/split_sections.py opt/rest.md idx/rest.tsv
lines=6993 bytes=397635 sections=107 max_section='StorageAccountCreate' 26244B 450lines max_line_chars=8399
$ python3 -I $Z/tools/split_sections.py opt/az-sa.md idx/az-sa.tsv --max-level 2
lines=3575 bytes=138617 sections=16 max_section='Commands' 26744B 112lines max_line_chars=604
$ python3 -I $Z/tools/split_sections.py opt/tmpl.md idx/tmpl.tsv
lines=2365 bytes=355428 sections=118 max_section='Azure Quickstart Templates' 216890B 326lines
```

- 計画の「412K 字で切断」は WebFetch の 100K 字上限で、learn 側の制限ではない（上の 200 と bytes で確認）。
- 手順: main が `a_fetch.py md` で取得 → `clean_page.py`（REST・ARM template ref は `--html`、az は `--dedupe-global-params`）→
  `split_sections.py` で行範囲索引（TSV）→ researcher に「索引 TSV + 担当節の start_line / lines」を渡し、Read の offset / limit で読ませる。
  分割コピーは作らない（`--write-dir` で作ることも可）。見出しはフェンス外の `##`/`###` のみで、タブ見出し `# [HTTP](#tab/HTTP)` とコード内の `# PREREQUISITES` は無視する。
- Read の行切断: REST Create の最長行（8,399 字、Go の結合行）を `Read offset=616 limit=1` で読み、末尾 `// }` まで欠けずに返った（その後のタブ目印追加で同じ行は 617 行目）。17 行が 2,000 字超。
- REST・ARM template reference・RBAC は B が spec / JSON から生成する方針なので、learn の描画ページは照合用（`<br>` 消失・Go 結合の影響を受けない）。
- 索引の実物: `$Z/evidence-A/rest.tsv` / `az-sa.tsv` / `tmpl.tsv`。

## 4. サービス棚卸しと割り当て（item 4）

### 4.1 入力と突き合わせ

```text
$ gh api repos/MicrosoftDocs/azure-docs/commits/main → 4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0（index.yml 取得に使用）
$ python3 -I $Z/tools/a_hub_products.py index.yml hub.md hub_products.tsv
index.yml products=184 live_md_cards=182 categories=22 only_in_yml=0 only_in_live=0
  （ライブのハブ（git_commit_id 58424577…、azure-docs-pr）と公開ミラーの index.yml の製品カードが一致。カテゴリは 21 + featured）
$ python3 -I $Z/tools/a_candidates.py hub_products.tsv bread.json candidates_v2.tsv → candidates=397 from_hub=181 from_bread=299 both=83
  （キーはカードの URL そのもの。初版は記事を指すカードを親ディレクトリへ寄せたため Azure Blob Storage・Face・Disk Storage・
    Table Storage 等が同じディレクトリの別カードに吸収されて消えていた → 修正済み）
  + 公開 azure-docs/articles 148 dir のうちサービス行の無い 37 dir、計画のツール系 15 docset（/cli/azure、azd、terraform、
    architecture、well-architected、CAF、developer/{javascript,python,rust}、/entra/workload-id、/azure/templates、/rest/api/azure、
    /azure/developer、reliability、quotas）→ candidates_ext3.tsv
$ python3 -I $Z/tools/a_services.py candidates_ext3.tsv ... doc_sources.tsv
services=376 merged_children=25 status={'GA': 296, 'preview': 3, 'retired': 54, 'dead-link': 23} toc_404=17 shared_toc_keys=39
$ python3 -I $Z/tools/a_assign.py services_raw.tsv services.tsv assign.tsv retirements.tsv
services=376 assign={'plan': 170, 'out': 152, 'proposed-new': 54} orphans=0
dup paths: 0 dup names: 0 rows: 376
ハブ 184 カード → いずれかの行の all_titles に載らないもの 1（Visual Studio Code、https://code.visualstudio.com/docs の外部リンク）
```

- キー = 転送後の着地パス（`/en-us`・クエリ除去・小文字）。openai / ai-foundry / ai-services → `/azure/foundry`（表示名は着地ページのタイトルに合う
  「Microsoft Foundry」）、cdn → `/azure/frontdoor`、update-center → `/azure/update-manager` 等が 1 行に集約される。パンくず由来の記事ページで親 docset が
  あるもの 25 件は `a_merged_children.tsv` に旧リンクとして記録（/azure ルートへは寄せない）。
- 状態の判定規則（`services.tsv` の status / status_basis）: dead-link = 着地 404（パンくずに残った古いリンク。退役の証拠にしない）、retired =
  `/previous-versions/` 転送 45・learn 外転送 7・/azure ルート転送 2・5 章の公式文で退役日経過 2（App Center・Data Manager for Agriculture）、
  deprecated = 公式文が "deprecated"（API for FHIR・Managed CCF）、retiring = 5 章の公式文で退役告知あり、partial-retiring = ACS、
  preview = ハブのカードかページタイトルに preview、**GA = 上記の印が無いこと**（GA の明記を確認したわけではない）。
  集計: GA 279 / preview 1 / partial-retiring 2 / retiring 13 / deprecated 2 / retired 56 / dead-link 23。
- TOC 404 の 17 件: dead-link / retired の転送先（azure.microsoft.com 等）と、TOC を持たないハブページ（`/entra/identity`、`/azure/governance`、
  `/azure/messaging-services`、`/azure/compliance`、`/azure/containers`、`/azure/developer`、`/azure/site-reliability-engineering`、`/visualstudio/windows`、
  `/shows/...`）。ハブページは子 docset の行が内容を持つ。
- 共有 TOC: 39 行が他行と同じ toc.json（例: Storage / Blob / Data Lake / Archive / Storage Explorer は `storage/blobs/toc.json` 898 ノード、Azure SQL 系は
  `azure-sql/toc.json` 1,059）。`toc_shared_with` 列に記録。ノード数はページ数ではない（他 docset へのリンクを含む）ため `toc_local_pages`（相対 href のユニーク数）も併記。
- 照合元 3 種: (1) `azure-services-resource-providers` ページ（`rp_map.tsv`、174 名前空間）。(2) B の `rest_providers.tsv`（588 行・316 spec dir）。
  (3) 公開 `azure-docs/articles` 148 dir（azure-docs-pr 由来の非退役行は全件ミラーに dir あり、行の無かった 37 dir は追加済み）。
- ライセンス tier（`license_tier` 列）: 原本リポジトリ名の `-pr` を除いた名前が公開リポジトリ一覧にあれば tier 1、無ければ tier 2。**entra-docs は B の判定
  （LICENSE と README の食い違い）に合わせて tier 3**。割り当て先が OUT 以外の 224 行: tier 1 175 / tier 2 45 / tier 3 3（`azure-rbac-identity` の
  managed identities・workload ID・identity platform）/ 不明 1。

主要 docset の TOC ノード（計画の観測値との比較）:

| docset | 計画の観測 | 今回 |
| --- | --- | --- |
| Foundry（/azure/foundry） | 989 | 1,288 |
| AKS | 985 | 1,265 |
| Blob・Data Lake（storage/blobs） | 712 | 898 |
| Cosmos DB | 646 | 790 |
| Functions | 435 | 540 |
| App Service | 279 | 343 |

規模の大きい docset: Databricks 6,679、Synapse 2,042、Connectors（Logic Apps / Power Platform 共有）1,821、Data Explorer 1,561、VM 1,198。
生成系: `/azure/templates` 61,225、`/rest/api/azure` 149,401（B の spec 生成で扱う）。

### 4.2 割り当て（`assign.tsv`）

| 区分 | 行数 |
| --- | --- |
| 計画のスキル | 170 |
| 新設提案（`skill_status=proposed-new`） | 54 |
| OUT: 退役済み（retired） | 56 |
| OUT: 計画の除外リスト（Entra テナント管理・Purview・Fabric / Power BI・Sentinel・DevOps・Arc・Azure Local / Stack・IoT・Operator Nexus・AVS・AVD） | 56 |
| OUT: dead-link | 23 |
| OUT: 退役告知あり → 索引のみ | 13 |
| OUT: deprecated（API for FHIR・Managed CCF） | 2 |
| OUT: その他（Visual Studio IDE、Operator Service Manager） | 2 |

計画スキルごとのサービス行: networking 26 / governance-cost 17 / virtual-machines 12 / storage-account 12 / key-vault-security 11 / ai-search-services 11 /
sql-relational 8 / bicep-arm 8 / apim-integration 8 / service-bus-events 7 / architecture 7 / analytics 6 / cli-azd 5 / rbac-identity 4 / monitor-insights 4 /
container-apps-acr 4 / aks 4 / cosmos-db-nosql 3 / app-service-swa 3 / services-index 2 / functions-host 2 / terraform 1 / sdk-rust 1 / sdk-python 1 /
sdk-js 1 / foundry-models 1 / foundry-agents 1。

**新設提案 14 スキル**（計画に担当が無い対象範囲内サービス。採否はユーザー判断）:

| 提案名 | 含めるサービス（サービス行） |
| --- | --- |
| `azure-machine-learning` | Machine Learning（653 ノード）、Data Science VM、Open Datasets |
| `azure-communication-services` | Communication Services（hub と overview の 2 行、764 ノード、部分退役あり） |
| `azure-redis` | Azure Managed Redis（Azure Cache for Redis は退役告知 → 索引のみ） |
| `azure-app-dev-services` | App Configuration、Maps、Notification Hubs、Fluid Relay、Service Connector |
| `azure-backup-recovery` | Backup、Site Recovery、Resiliency in Azure（旧 Business Continuity Center）、Chaos Studio |
| `azure-migrate-transfer` | Azure Catalyst（旧 Azure Migrate）、Migration hub、Resource Mover、Data Box、Data Box Gateway、Import/Export、Storage Mover |
| `azure-storage-solutions` | NetApp Files、Elastic SAN、Managed Lustre |
| `azure-developer-tools` | App Testing（Load Testing + Playwright Workspaces）、DevTest Labs、DevTest offer、Jenkins（Dev Box / ADE / Lab Services は退役告知で索引のみ） |
| `azure-health-data-services` | Health Data Services（FHIR / DICOM / Events）、Health Bot |
| `azure-service-fabric` | Service Fabric（523 ノード） |
| `azure-enterprise-workloads` | SAP on Azure、Large Instances、Oracle on Azure、Nutanix Cloud Clusters |
| `azure-native-isv` | Azure Native ISV Services（Datadog / Elastic / Confluent 等 10 行） |
| `azure-specialized-services` | Quantum、Planetary Computer、Microsoft Discovery、Data Manager for Energy |
| `azure-databricks` | Azure Databricks（6,679 ノード、原本 databricks-pr。規模と所有の判断が要る） |

境界の判断（計画が名指しした曖昧なもの）: Defender for Cloud → `azure-key-vault-security`、Azure Policy（REST の `resources/.../Microsoft.Authorization/policy`、
machine configuration の `guestconfiguration` を含む）/ 管理グループ / Resource Graph → `azure-governance-cost`、Container Instances → `azure-container-apps-acr`、
Batch / CycleCloud / HPC → `azure-virtual-machines`、Data Factory → `azure-analytics`、Logic Apps → `azure-apim-integration`、Redis / Communication Services /
Machine Learning / Backup → 上表の新設、Entra は managed identities・workload ID・identity platform（アプリ登録）だけ `azure-rbac-identity`、他の `/entra/**` は OUT、
Managed DevOps Pools（docs は `/azure/devops/` 配下）は Azure DevOps と同じく OUT。

### 4.3 REST provider・`az` グループ・SDK パッケージ・RBAC の割り当て（B の表を結合）

```text
$ python3 -I $Z/tools/a_assign_providers.py rest_providers.tsv assign_providers.tsv
provider_rows=588 {'out': 178, 'plan': 271, 'proposed-new': 139} orphan_dirs=0 unused_table_dirs=6
$ python3 -I $Z/tools/a_assign_az.py az_groups.tsv assign_az.tsv
groups=290 commands_by_status={'out': 3833, 'plan': 8099, 'proposed-new': 2393} orphans=0 unused_rules=[]
$ python3 -I $Z/tools/a_assign_sdk.py sdk_packages.tsv assign_sdk.tsv
packages=972 {'plan': 531, 'out': 197, 'proposed-new': 196, 'cross': 48} orphan_dirs=0
$ python3 -I $Z/tools/a_assign_rbac.py assign_providers.tsv rbac_ops_by_provider.tsv rbac_roles.tsv assign_rbac_ops.tsv assign_rbac_roles.tsv
providers=170 {'out': 45, 'assigned': 107, 'parse_noise': 18} roles=507 {'multi': 317, 'single': 190}
$ python3 -I $Z/tools/a_assign_consistency.py rp_map.tsv assign.tsv assign_providers.tsv assign_consistency.tsv ; echo rc=$?
mismatches=10 allowed=10 unexplained=0
rc=0
```

- REST は spec dir 単位（`a_assign_providers.py` の表。dir の重複登録はスクリプトが拒否）。同じ dir に複数スキルの製品が同居するものは spec パス接頭辞で上書き
  （`cognitiveservices/data-plane` → `azure-ai-search-services`、`.../OpenAI*` → `azure-foundry-models`、`.../CustomVision*` → OUT（退役告知）、
  `.../Personalizer` → OUT、`ai/data-plane/AIAgents`・`AIProjects` → `azure-foundry-agents`、`resources/.../Microsoft.Authorization/policy` →
  `azure-governance-cost`、`compute/.../Microsoft.ContainerService` → `azure-aks` 等）。`unused_table_dirs=6` は表にあって spec に無い dir 名で害は無い。
- **退役・索引のみの整合**: サービス側で OUT にしたものは REST / `az` / SDK でも OUT にそろえた（devcenter = Dev Box・ADE、labservices、datashare、automanage、
  redis = Azure Cache for Redis（Managed Redis は redisenterprise）、datacatalog、blueprint、appplatform、`az dedicated-hsm` / `cloud-service` / `hpc-cache` 等）。
  `a_assign_consistency.py` は RP ページの名前空間 → docs リンクでサービス側と REST 側のスキルを突き合わせ、残る 10 件はすべて理由つきの意図した分割
  （1 名前空間に退役製品と現役製品が同居: Microsoft.Cache / HealthcareApis / HardwareSecurityModules / StorageCache、spec dir で分割: Microsoft.Authorization、
  RP ページ側のリンクずれ: DataLakeStore / DevTestLab / HanaOnAzure / RedHatOpenShift / Intune、AKS と Arc で共有: KubernetesConfiguration）。
  同居の 4 件は Phase 2 の生成時に退役側の operation を Notes で明記する。
- `az` はトップレベル群単位。`network`（1,447 コマンド）・`iot`（830、OUT）・`monitor`（361）等はスキル内でサブグループ分割が要る。
- SDK は `list_owner = azure-sdk-<lang>`（一覧上の担当）と `samples_owner`（サービス固有 samples の担当）の 2 列。`cross` 48 は core / identity 等。
  sdk dir が spec dir と違う 76 dir は前方一致（`inferred` と reason に明記）と `SDK_EXTRA` 表で補った。Anomaly Detector / Metrics Advisor / Content Moderator は
  退役状況を Phase 0 で確認していないため `confirm` 付きで `azure-ai-search-services` に置いた。
- RBAC: 名前空間 → スキルは REST の割り当てから引き、REST に無い名前空間は `RBAC_EXTRA` 表。ロールはそのロールの providers 列の名前空間の担当スキルの集合
  （317 ロールが複数スキルにまたがる）。**B への申し送り: `rbac_ops_by_provider.tsv` に見出し行 "Next steps" が 18 行混入している。**
- **B の `assign_b.tsv` との差**: B の表は A の旧版を基にした暫定版で、現行 A と rest 18 行・rbac 14 行・az 163 群が異なる
  （`kind|id` で突合: rest same 570 / diff 18、rbac same 138 / diff 14、az same 127 / diff 163）。B は見積もりを
  `assign_providers.tsv` / `assign_az.tsv` / `assign_sdk.tsv` / `assign_rbac_ops.tsv` から引き直すこと。
- `confirm` と書いた割り当て（推定を含む）: サービス 26 行（`awk -F'\t' 'NR>1 && $5!="out" && $6 ~ /confirm/' assign.tsv | wc -l` → 26。うち計画スキル側 14 行:
  Bot Service、SRE Agent、Managed Cassandra、ARO、Automation、Defender EASM、Azure Copilot、China / Government、Connector Namespace、Adaptive Virtual Patching、
  Agent Grid、compliance、education-hub。残り 12 行は新設提案側）と、REST / az / SDK / RBAC の reason 列に `confirm` があるもの。

### 4.4 旧名（`old_names.tsv`、18 行）

公式文で確認できた 11 件（文・URL・updated_at・git_commit_id 付き）: Azure AD → Microsoft Entra ID、Azure Migrate → Azure Catalyst、
Azure Copilot Migration Agent → Azure Catalyst agent、vCore-based Azure Cosmos DB for MongoDB → Azure DocumentDB、Azure AI Studio / Azure AI Foundry →
Microsoft Foundry（表の行）、Azure AI Services → Foundry Tools（表の行）、Azure Business Continuity Center → Resiliency in Azure、DocumentDB → Azure Cosmos DB、
Azure Purview → Microsoft Purview data governance、Azure IoT Operations → Azure IoT Operations Standard、Windows Embedded → Windows for IoT。
転送のみで文が見つからない 7 件は `evidence_type=redirect-only` と明記（Azure OpenAI Service、Playwright Testing → App Testing、CDN → Front Door、
update-center → Update Manager、BareMetal Infrastructure → Nutanix、Service Bus Relay → Azure Relay、ai-services ハブ → Foundry）。
記憶からの補完はしていない（例: Trusted Signing → Artifact Signing は docs パス `/azure/artifact-signing` と SDK 名 `trustedsigning` の並存だけ観測、改名文は未確認）。

## 5. 退役（item 6、`retirements.tsv` / `a_retire_quotes_pages.tsv` / `a_retire_quotes_prev.tsv`）

| サービス | 公式文（抜粋、verbatim） | 出典 / updated_at | 提案 |
| --- | --- | --- | --- |
| Media Services | "Azure Media Service announced its retirement on June 30, 2024 in June 2023." | /previous-versions/azure/media-services/latest/azure-media-services-retirement（2024-10-23） | OUT（退役済み） |
| Database for MariaDB | "Azure Database for MariaDB is on the retirement path. We strongly recommend that you migrate to Azure Database for MySQL." | /previous-versions/azure/mariadb/overview（2024-10-31） | OUT（docs は previous-versions、日付は本文に無い） |
| Data Lake Analytics | "Azure Data Lake Analytics retired on 29 February 2024." | /previous-versions/azure/data-lake-analytics/data-lake-analytics-overview（2024-03-06） | OUT |
| Azure Blueprints | "Azure Blueprints (Preview) will be **retired on January 31, 2027**, with a phased retirement that began July 31, 2026." | /azure/governance/blueprints/overview（2026-10-31） | 索引のみ |
| Spring Apps | "On March 17, 2025, all Azure Spring Apps plans, including Basic, Standard, and Enterprise plans, entered a three-year retirement period, and will be retired on March 31, 2028." | /azure/spring-apps/basic-standard/retirement-announcement（2026-11-24） | 索引のみ |
| Playwright Testing | 文は見つからず（`/azure/playwright-testing/...` → `/azure/app-testing/` へ転送のみ） | — | OUT（後継 Playwright Workspaces は App Testing で収録） |
| App Center | "Visual Studio App Center is scheduled for retirement on March 31, 2025." | /appcenter/retirement（2026-04-15） | OUT |
| Dev Box | "Microsoft Dev Box retires at 17:00 UTC on 18 September 2028." / "The service starts its closing-down period at 16:00 UTC on 14 September 2026." | /azure/dev-box/dev-box-retirement-guide（2026-11-30） | 索引のみ |
| Deployment Environments | "Azure Deployment Environments retires on February 22, 2027." | /azure/deployment-environments/deployment-environments-retirement-guide（2026-11-30） | 索引のみ |
| Lab Services | "Azure Lab Services will be retired on June 28, 2027, ..." | /azure/lab-services/retirement-guide（2026-08-18） | 索引のみ |
| Data Share | "Azure Data Share retires on **November 12, 2029**." / "You can no longer create new Azure Data Share accounts, ..." | /azure/data-share/retirement（2026-11-12） | 索引のみ |
| Cloud Services (extended support) | "As of March 31, 2025, cloud Services (extended support) is deprecated and will be fully retired on March 31, 2027." | /azure/cloud-services-extended-support/overview（2026-08-12） | 索引のみ |
| Azure Cache for Redis | "Azure Cache for Redis announced its retirement timeline for all SKUs. We recommend moving your existing Azure Cache for Redis instances to Azure Managed Redis as soon as you can."（日付は本文に無く techcommunity ブログへのリンク） | /azure/azure-cache-for-redis/cache-overview（2026-08-18） | 索引のみ（Managed Redis は収録） |
| Automanage | "On September 30, 2027, the Azure Automanage Best Practices service will be retired." | /azure/automanage/overview-about（2025-07-02） | 索引のみ |
| Dedicated HSM | "**Azure Dedicated HSM is being retired.** Microsoft will fully support existing Dedicated HSM customers until July 31, 2028. No new customer onboardings are accepted." | /azure/dedicated-hsm/overview（2026-10-06） | 索引のみ |
| Custom Vision | "Microsoft is announcing the planned retirement of the Azure Custom Vision service. Microsoft will provide full support for all existing Azure Custom Vision customers until 9/25/2028." | /azure/ai-services/custom-vision-service/overview（2026-11-23） | 索引のみ |
| API for FHIR | "Microsoft deprecated Azure API for FHIR on **September 30, 2026**." | /azure/healthcare-apis/azure-api-for-fhir/overview（2025-11-21） | OUT |
| Data Manager for Agriculture | "**Microsoft Azure Data Manager for Agriculture (Preview) will be retired on September 1, 2025.**" | /azure/data-manager-for-agri/overview-...（2025-04-11） | OUT |
| Managed CCF | "Azure Managed Confidential Consortium Framework (Managed CCF) is being **deprecated** and will no longer receive updates or support." | /azure/confidential-ledger/managed-confidential-consortium-framework-migration | OUT |
| Communication Services（部分） | "... plan your transition for impacted **Azure Communication Services (ACS)** services and SDKs before **September 30, 2028**." | /azure/communication-services/acs-retirement-and-breaking-changes-guide（2026-11-20） | 収録 + 該当ページの Notes |

その他、ハブ・パンくず由来で転送により retired と判定した行（`/previous-versions/` 45・learn 外 7・ルート 2。例HPC Cache、Avere vFXT、SQL Edge、Communications Gateway（"will retire on October 30, 2025"）、
StorSimple、Private 5G Core、Health Insights、Personalizer（"being retired on the 25th of August, 2026"）、Batch AI、Classic VM、Service Fabric Mesh、
Internet Analyzer、Data Lake Storage Gen1、Blockchain 等）は OUT。API for FHIR と Managed CCF は公式文が "deprecated" なので status を deprecated とし OUT。引用候補は `a_retire_quotes_prev.tsv`。HANA Large Instances は "sunset mode and doesn't
accept new customers anymore"（/azure/sap/workloads/get-started）で、SAP 行の Notes 候補。

**提案する規則**: 退役済み → OUT（索引に退役文 1 行）／退役告知あり（退役期間中・新規受付停止を含む）→ 索引のみ（深層スキルに入れない）／
部分退役 → 収録して該当ページの Notes に公式文。Spring Apps・Dev Box・Data Share のように退役日が 2028〜2029 年のものも「索引のみ」に入れたのは、
新規利用を勧めない告知（退役期間・closing-down・新規作成不可）が出ているため。収録したい場合は個別に戻す。

## 6. 命名衝突（item 7）

```text
$ gh api repos/microsoft/azure-skills/commits/HEAD → 8b76fa8910dcf7a133b2b71cf29f9e1193b50f49  SKILL.md files: 93（name 58 種）
$ gh api repos/microsoft/skills/commits/HEAD       → 47eb3888eb42aef074fcb617931bf6e5934e45d9  SKILL.md files: 215（name 213 種）
$ python3 -I $Z/tools/a_fetch.py urls.txt raw 4 0.25 fetch.tsv html → requested=308 statuses={200: 308}
$ python3 -I $Z/tools/a_name_check.py fetch.tsv planned_names.txt builtin_skill_ids.tsv $R/skills name_check.tsv
official_names=213 builtin_ids=8 repo_skills=191 planned=41 collisions=0 near=3
near: azure-storage-account ~ azure-storage / azure-ai-search-services ~ azure-ai / azure-storage-solutions ~ azure-storage
```

- 公式名はフロントマター `name` とディレクトリ名の両方で照合。計画が避けるとした 11 名（azure-ai / azure-compute / azure-storage / azure-kubernetes /
  azure-messaging / azure-deploy / azure-diagnostics / azure-kusto / azure-reliability / microsoft-foundry / entra-app-registration）は全件、両公式リポジトリに実在。
- 組み込み ID（item 13 で取得）: Codex `imagegen` / `openai-docs` / `skill-creator` / `skill-installer` / `review-agent`（最後は `.system` にあり prompt には出ない）、
  OpenCode `opencode` / `report` / `browser`。
- 公式側には `azure-local` / `azure-compliance` / `azure-quotas` / `azure-aigateway` / `azure-cloud-migrate` / `azure-advisor` 等もある。新設名を変えるときは再照合する。
- 既存 191 スキルの description のキーワード（`keyword_collisions.tsv`）: Functions 6 / Storage 5 / Queue 1（bullmq）/ Table 3 / Blob 1（vercel）/
  Kubernetes 2 / Redis 4 / SQL 7 / PostgreSQL 4 / Terraform 4 / Identity 6 / Foundry 4 / OpenAI 11 / MCP 23 / Agent 20。Key Vault / AKS / Cosmos /
  Service Bus / Event Grid / Entra / Bicep / App Service / Container Apps / Front Door / API Management は 0。

## 7. 三ツール導入確認（item 13）

```text
T=$S/install-test（HOME / CLAUDE_CONFIG_DIR / CODEX_HOME / XDG_* / npm_config_cache を全部 $T に向けた。AWS 0-10 と同じ env 直書き）
npx -y skills add $R --skill vitest -a claude-code -a codex -a opencode -y → install rc=0
  ✓ ./.agents/skills/vitest  universal: Codex, OpenCode  symlinked: Claude Code（.claude/skills/vitest -> ../../.agents/skills/vitest）
npx -y skills add $R --list → list rc=0  ◇  Found 191 skills
codex debug prompt-input → codex rc=0、スキル行: imagegen / openai-docs / skill-creator / skill-installer（file: r0/...）、vitest（file: r1/vitest/SKILL.md）
opencode serve + GET /api/skill:
  1 回目（最初の非空応答で打ち切り）: opencode / report のみ ← 起動直後の部分リスト
  2 回目（vitest が出るまでポーリング）: poll 2: opencode report browser vitest（vitest は .agents/skills/vitest/SKILL.md、description 391 字）
```

- バージョンは AWS と同じ（codex-cli 0.170.0 / opencode v2.2.7）で、結果も AWS 0-10 と同じ（AWS: "Codex 0.170.0 / OpenCode v2.2.7 で認識"、
  組み込み Codex 4 件・OpenCode 3 件、vitest description 391 字）。**差分は OpenCode の起動直後の部分応答だけ**で、手順に
  「対象 ID が出るまでポーリング（2 秒 × 最大 15 回）」を追加する。
- 漏れ確認（marker より新しいファイル）: 実 CLAUDE_CONFIG_DIR（本セッションの transcript を除く）0、実 CODEX_HOME 0、`~/.agents` 0、`~/.claude` 0、
  `~/.config/opencode` 0、`~/.local/share/opencode` 0、`~/.cache/opencode` 0、`~/.npm/_npx` 0、`$R/.agents` 0、`$R/.claude/skills` 0、`$R`（`.git` と `_/` を除く）0。
  `~/.codex` だけ 1 件（`.codex-global-state.sqlite` 01:27:50、のちに `sqlite/codex.db-wal`）が更新されたが、`lsof` で ChatGPT.app（PID 680）と別の常駐 codex（PID 2159）が
  保持しており、`codex debug prompt-input` を 2 回再実行した直後・待機 6 秒とも `~/.codex` と実 CODEX_HOME の更新は 0 件だった → 本テスト由来ではないと判断（常駐アプリの書き込み）。

## 未解決の質問（ユーザー判断）

1. **新設提案 14 スキル**の採否と名前（特に `azure-databricks`（6,679 ノード、原本 databricks-pr）・`azure-native-isv`・`azure-specialized-services`・
   `azure-enterprise-workloads` は「対象外にする」選択肢もある）。
2. **退役告知ありを「索引のみ」にする規則**でよいか（Spring Apps 2028、Dev Box 2028、Data Share 2029、Custom Vision 2028 も索引のみになる）。
3. `confirm` 付きの割り当て（4.3 の 26 サービス行と REST / az / SDK の reason 列）の確認。特に Connectors（1,821 ノード、Power Platform と共有）を
   `azure-apim-integration` に入れるか、Operator Service Manager・Windows ESU・Connected Cache を OUT にしてよいか。
4. 取得方式: Learn md（Accept ヘッダー）+ 表・H1 の要るページだけ HTML も取って `--html` 復元、でよいか（全ページ HTML 併取得なら取得量約 2 倍）。
5. B の tier 2（公開ミラー無し）の判断次第で、割り当て先 OUT 以外の 45 サービス行（AKS・Foundry・Cosmos DB・Key Vault・PostgreSQL 等）の手書きページの扱いが変わる。
   tier 3（entra-docs）の 3 行は `azure-rbac-identity` の中核（managed identities・workload ID・アプリ登録）なので先に判断が要る。
7. **B の提案（tier 1 は公開ミラーの Markdown を `git_commit_id` で pin して取る）と A の計測の食い違い**: 原本ミラーは `[!INCLUDE]` 19 件・`:::code` 9 件が
   未解決で、5 ページ中 2 ページでフェンス数が Learn md より少ない（1.3 節）。A の提案は「転記は Learn md、pin と照合は原本ミラー」。どちらにするか。
8. Anomaly Detector / Metrics Advisor / Content Moderator / LUIS の退役状況は Phase 0 で未確認（`confirm` 付きで収録側に置いた）。
6. `az` の `network`（1,447 コマンド）等の巨大グループはスキル内のサブグループ分割で足りるか、スキルを分けるか（B の見積もりと合わせて判断）。

## 作成したファイル

durable（`$Z`）:

- `phase0-A.md`（本書）
- `tools/`: `a_fetch.py`（取得器、md/mdq/html/head、en-us 以外拒否、429/503 で停止）、`a_md_html_parity.py`、`a_code_parity.py`、`a_scan_noise.py`、
  **`clean_page.py`**、**`split_sections.py`**、`a_hub_products.py`、`a_candidates.py`、`a_landing_meta.py`、`a_toc_nodes.py`、`a_services.py`、`a_rp_page.py`、
  **`a_assign.py`**、**`a_assign_providers.py`**、**`a_assign_az.py`**、**`a_assign_sdk.py`**、**`a_assign_rbac.py`**、**`a_assign_consistency.py`**、
  `a_retire_quotes.py`、`a_rename_quotes.py`、`a_name_check.py`
- `data/`（B と共有）: **`services.tsv`**（376 行）、**`assign.tsv`**（376 行）、**`assign_providers.tsv`**（588 行）、**`assign_az.tsv`**（290 行）、
  **`assign_sdk.tsv`**（972 行）、**`assign_rbac_ops.tsv`**（152 行 + 見出し混入除外 18）、**`assign_rbac_roles.tsv`**（507 行）、`assign_consistency.tsv`、
  **`old_names.tsv`**（18 行）、**`retirements.tsv`**（19 行）、`services_raw.tsv`、`a_merged_children.tsv`、`rp_map.tsv`、`a_code_parity_rust.tsv`、
  `name_check.tsv`、`official_skill_names.tsv`、`official_skill_repos_sha.tsv`、`builtin_skill_ids.tsv`、`planned_names.txt`、`keyword_collisions.tsv`、
  `a_toc_nodes.tsv`、`a_toc_override.tsv`、`a_landing_meta*.tsv`、`a_landing_all.tsv`、取得ログ `a_fetch_*.tsv` / `a_ratelimit_*.tsv`、
  計測 `a_md_html_parity.tsv` / `a_code_parity.tsv`、引用 `a_retire_quotes_pages.tsv` / `a_retire_quotes_prev.tsv` / `a_rename_quotes.tsv`、
  `hub/`（index.yml・bread.json・hub.md・hub_products.tsv・candidates*.tsv・toc_urls.txt・azure_docs_public_articles_dirs.txt・azure-services-resource-providers.md）、
  `toc/`（toc.json 314 件、30MB。`/azure/templates`・`/rest/api/azure` の巨大 TOC を含む）
- `evidence-A/`: `storage-account-create.before.md` / `.after.md` / `.after.md.meta.json`、`clean_page_stats_default.txt` / `_html.txt` / `_options.txt`、`noise_scan_before.tsv` /
  `noise_scan_after.tsv`、`rest.tsv` / `az-sa.tsv` / `tmpl.tsv`（長いページの節索引）、`install.log`、`list.log`、`codex-prompt.json`、`opencode-skill2.json`

scratch（`$S`、残置。不要なら手動で整理）: `probe/`、`sample/{md,html,mdq}`、`hub/`、`landing{,2,3,4,5}/`、`rust/`、`pn.txt`、`toc/json`、`retire/`、`names/`、`moniker/`、
`raw/`、`clean/{in,out,opt,opt_all,idx}`、`names_official/raw`、`install-test/`、`ov.tsv`。

注意: `a_assign_providers.py` は part B の `rest_providers.tsv` の列名変更（`n_preview_only_C` → `n_preview_only`）に追随済み。
B が列や行を変えたら `a_assign_providers.py` / `a_assign_az.py` / `a_assign_sdk.py` / `a_assign_rbac.py` / `a_assign_consistency.py` を再実行し、
`orphan` 0・`unexplained` 0 のままか確認する。
