# AWS Phase 0 — part A（docs 側の実測）

実測日 2026-12-01。全数値は下記コマンドの出力から転記（推測値なし）。変数は brief-phase0-common.md に従う:
`R=<REPO_ROOT>`、`A=$R/_/tools/aws`、
`S=<SCRATCH>/aws`。
UA は全リクエストで `Mozilla/5.0 (docs-research)`。AWS API・認証情報・`aws` コマンドは一切使っていない。ファイル削除なし。

## 結論の要約

| 項目 | 結論 |
| --- | --- |
| 0-1 索引 | ルート `llms.txt` → ガイド 978 件（ガイド 972 + ハブ 6）。`guides.tsv` 978 行。列挙ページ合計 144,384。full.md あり 967 / なし 5 / 未確認 6（ハブ） |
| 429 閾値 | 8 並列・7.52 req/s まで 429 / 503 / スロットリング **0 件**（閾値は未到達）。安全並列度は **4（約 3.9 req/s）** を提案 |
| twin の形式 | `.md` twin はサンプル 32 ページ（21 ガイド）すべて `text/markdown`。ナビ・パンくず・JSON-LD・フィードバック欄は**元から無い**。本文テキスト（コード・表・Note 本文）は HTML と同等。**ただし Note / Important / Warning のラベルは 158 件中 87 件で落ちる**（主に API の パラメータ説明内）。一次ソースに採用可、ラベルの扱いは要判断 |
| 0-2 clean_twin.py | 作成済み。サンプル 22 ページで 12,031 → 11,712 行（−319 行）。コードフェンス・表行・タブ見出しの数は全ページで不変 |
| 0-3 AI 生成節 | 「Constraints (AI generated)」は走査範囲（API Reference の full.md 341 件 + 第 1 波候補 15 ガイド）で **S3 PutObject の 1 節のみ**（2 例目なし。他のガイド種別は未走査）。**転記しない（clean_twin.py 既定で削除）**を提案 |
| 0-4 JS SDK v3 | `aws/aws-sdk-js-v3` タグ `v3.1181.0` の `clients/*/src/commands/*.ts`（doc comment）と `src/models/models_*.ts`。レンダリング版 API リファレンスは SPA で取得不可 |
| 0-7 Rust SDK | `awslabs/aws-sdk-rust` タグ `release-2026-11-30` + `versions.toml` の crate 版 + docs.rs の版付き URL で pin。共通（aws-config / smithy runtime）とサービス別に分割 |
| 0-10 3 ツール導入 | **動作した**（npx skills add → Codex 0.170.0 / OpenCode v2.2.7 で認識、$S 外への書き込み 0 件） |
| 境界 | 188 スキル中 88 スキル・724 ファイルに AWS 固有語。距離線候補 40 スキル 116 ページ（`boundary-candidates.tsv`） |

## 0-1 索引と twin

### ルート llms.txt とガイド一覧

```text
$ python3 -I $A/tools/a_fetch_urls.py ...  (root)
https://docs.aws.amazon.com/llms.txt  200 text/plain; charset=utf-8 394074
$ wc -l $S/llms/root-llms.txt        → 2459
$ python3 -I $A/tools/parse_root_llms.py $S/llms/root-llms.txt $A/guides-raw.tsv   → rows=978
$ python3 -I $A/tools/a_build_guides_tsv.py $A/guides-raw.tsv $A/ratelimit-log.tsv $A/fullmd-head.tsv $A/guides.tsv $A/a-case-override.tsv  → rows=978
```

- ルート llms.txt の 1 行に、最後のガイド項目と後続項目が連結された行があるため、行単位でなく `- [` で分割した。
- 末尾 6 件はハブ（prescriptive-guidance / whitepapers / solutions / wellarchitected / architecture-diagrams / ai）。
- `guides.tsv` の列: `llms_url, product, guide_type, type_by, title, llms_status, pages_listed, sub_llms_listed, llms_chars, full_md_status, full_md_bytes`。
  `product` はタイトルから種別語を除いたもので、part B のサービス ID との対応付けは part B 側の担当。

guide_type（`awk -F'\t' 'NR>1{print $3}' guides.tsv | sort | uniq -c`）:

| 種別 | 件数 | 種別 | 件数 |
| --- | --- | --- | --- |
| API Reference | 342 | Release Notes | 10 |
| User Guide | 272 | Getting Started Guide | 7 |
| Developer Guide | 135 | Reference | 6 |
| Other（機械判定不能） | 87 | Reference Guide | 3 |
| Guide | 59 | Tutorial / Best Practices Guide | 2 / 2 |
| Certification Exam Guide | 16 | Template Reference / Command Line Reference | 1 / 1 |
| Administrator Guide | 16 | Hub (6 種) | 6 |
| Administration Guide | 13 | | |

判定根拠（`type_by`）: title 867 / url 18 / hub 6 / 判定不能 87。

規模（guides.tsv 集計）: `pages_sum 144384 chars_sum 29062804 max_pages 3788`。

full.md（`$A/fullmd-head.tsv`、HEAD 972 件）:

```text
requested=972 ... rate=3.87/s statuses={200: 972}
```

- **全件 200 だが 5 件は `text/html` のソフト 404**（存在しないパスにも 200 + HTML が返る）。有無は Content-Type で判定する。
  該当: AmazonECS bestpracticesguide、deepracer developerguide / student-userguide、hands-on deploy-lamp-lightsail、nspm `.../APIReference//`。
- full.md あり 967 件の合計 954,291,428 bytes。最大は code-library/ug 62,868,816、config dg 22,469,717、service-authorization 20,299,008、
  sagemaker dg 17,422,767、cli/latest UG 14,266,226、bedrock UG 12,395,678。API Reference の full.md は 341 件・212,780,269 bytes。
- 966 件のガイド llms.txt が full.md を `[Complete guide (single file)]` としてリンク。

macOS の大文字小文字非区別で 1 件衝突（`mediapackage/latest/APIReference` と `.../apireference`）。977 件成功に対し保存 976 ファイル。
個別に `$S/llms/case1` `case2` へ再取得し `a-case-override.tsv` で差し替えた。**本番 DL も URL をそのままファイル名にすると衝突する**ので、
保存名にハッシュか連番を足すこと。

### 階層 llms.txt（第 3 階層）

```text
$ python3 -I $A/tools/a_fetch_urls.py $S/sub-llms.txt $S/llms/sub 4 0.25 $A/sub-llms-log.tsv
requested=322 ... rate=3.89/s statuses={200: 321, 404: 1}     (404 = AWS_LookoutEquipment)
```

サブ llms を持つのは 5 ガイド: CloudFormation TemplateReference 272、prescriptive-guidance 237、whitepapers 164、wellarchitected 50、solutions 41。
CloudFormation TemplateReference は名前空間別 llms 271 件 → リソース型 1,470、ユニーク `.md` 13,061 ページ。

### twin サンプル（32 ページ・21 ガイド、API Ref と IAM UG を含む）

```text
$ awk -F'\t' '$1 ~ /\.md$/ {...} $1 ~ /\.html$/ {...}' $A/twin-sample-log.tsv
md_rows=32 md_markdown=32 md_guides=21 html_rows=22 html_guides=19
```

内訳: HTML と対で取った 22 ページ（`$S/twins/md`。IAM UG×3、IAM API、STS API、S3 API / UG、Lambda DG×2 / API、DynamoDB API / DG、
CFN TemplateReference、CLI UG、JS v3 DG、CDK v2 guide、Bedrock UG / API、SQS API、EC2 UG、Organizations UG、ECS DG）+ 0-3 用の API ページ 10 件
（`$S/twins/md-ai`。kms・EC2 API 等を含む）。ほかに CFN の第 3 階層 llms 1 件（`AWS_Lambda/llms.txt`、`text/plain`）を同じログに記録し、
`$S/twins/md` に置いている（clean_twin.py の対象外）。`.md` 32 件すべて `200 text/markdown; charset=utf-8`、HTML 22 件は `200 text/html`。MD は HTML の 25〜50% の大きさ（例: PutObject 71,296 vs 132,207 bytes）。
Bedrock `conversation-inference-call.md` は 132 bytes の `(moved)` スタブ。

HTML にあって twin に無いもの（`grep -l` のファイル数、HTML 22 / MD 22）:

```text
application/ld+json: html_files=22 md_files=0
Did this page help:  html_files=22 md_files=0
breadcrumb:          html_files=22 md_files=0
Javascript is disabled: html_files=22 md_files=0
Document Conventions: html_files=22 md_files=0
awsdocs-tabs:        html_files=6  md_files=0
```

本文の同等性（ページ別 `<pre>` 数 vs フェンス数、Note の本文テキスト照合）:

- コード: 22 ページ中 21 ページで HTML の `<pre>` 数 = twin のフェンス数（例: cdk hello-world 65/65、cli-configure-files 76/76）。
  例外は IAM condition operators（HTML 78 vs フェンス 15）。twin の表セル内に生 HTML の `<pre>` が 63 個あり（`grep -o '<pre' | wc -l` → 63、
  例 `|  <pre>"StringEquals": {<br />...`）、15 + 63 = 78 で全数が残る。
- Note / Important / Warning（`python3 -I $A/tools/a_note_parity.py $S/twins/html $S/twins/md $A/note-parity.tsv`。HTML の `awsdocs-note` ブロックごとに、
  本文が twin にあるか、本文の直前 40 字以内に `**Note**` 等のラベルがあるかを照合）:

  ```text
  blocks=158
    kind=note container=dl text_in_md=yes label_before=no: 64
    kind=note container=dl text_in_md=yes label_before=yes: 22
    kind=note container=top text_in_md=yes label_before=yes: 17
    kind=important container=top text_in_md=yes label_before=yes: 10
    kind=note container=list text_in_md=yes label_before=yes: 10
    kind=note container=top text_in_md=yes label_before=no: 7
    kind=note container=table text_in_md=yes label_before=no: 6
    kind=important container=dl text_in_md=yes label_before=no: 5
    kind=warning container=top text_in_md=yes label_before=yes: 4
    kind=important container=top text_in_md=yes label_before=no: 4
    kind=important container=list text_in_md=yes label_before=yes: 4
    kind=warning container=dl text_in_md=yes label_before=yes: 2
    kind=important container=dl text_in_md=yes label_before=yes: 1
    kind=warning container=dl text_in_md=yes label_before=no: 1
    kind=tip container=top text_in_md=yes label_before=yes: 1
  ```

  - **本文は 158 / 158 件が twin に残る**（タグ・Markdown リンク先・`\!` 等のエスケープ・句読点前の空白を正規化して照合）。
  - **ラベルは 87 / 158 件（55%）で落ちる**: dl（API のパラメータ説明・CFN のプロパティ説明）内 70、トップレベル 11、表セル内 6。
    種別では note 77、important 9、warning 1。ページ別では ECS task_definition_parameters 42、DynamoDB getting-started-step-1 14、
    PutObject 8、cli-configure-files 8、SQS SendMessage 4 ほか。
  - 実例: SQS SendMessage の `QueueUrl` の説明では HTML の Note「Queue URLs and names are case-sensitive.」が twin ではただの段落になる
    （`The URL of the Amazon SQS queue to which a message is sent.  ` の次行）。ECS の表セル内では
    `<tr><td> 8192 (8 vCPU)  This option requires Linux platform <code>1.4.0</code> or later.` のように本文だけが残る。
  - 一方、PutObject の箇条書き直後の `**Note**  ` + `This functionality is not supported for directory buckets.` や EC2 の `**Warning**  ` はラベル付きで残る。
  - 照合はキー 40 字の部分一致による機械判定で、ラベル判定は「直前 40 字」の近似（`$A/note-parity.tsv` に全 158 件の行あり）。
- 表: 単純な表は GFM（`| --- ` 20 個）、結合セル等の複雑な表は生 HTML `<table>` のまま（MD 2 ファイル）。
- タブ: `------` 区切り + `#### [ Lang ]` 見出し（tab_separator 73 / tab_heading 55）。
- コードフェンスの言語: 無指定 521、json 33、javascript 31、bash 30、python / java / go / csharp 各 7 等。

twin 固有の差分（HTML には無い）: IAM ポリシー JSON の `"Version":"2012-10-17",` 直後の空白列（`od -c` で `\t \t   \t   \t`）、
長いパスの U+200B（cdk hello-world 8 個）、`**** –**` の二重太字、`<a name="...">` アンカー、相対 `.md` リンク。

**判定: twin を一次ソースに採用する。** full.md は見出しが 1 段下がり（ページ H1 → `## `）冒頭に著作権表示と目次が付くため、
ページ単位の転記には per-page twin を使い、full.md は全文 grep・網羅検査用に限るのが扱いやすい。

### レート制限（429 閾値）

`$A/ratelimit-log.tsv`、`a_fetch_urls.py`（429 / 503 で即停止する実装）:

```text
parallel=1 interval=1.0   requested=20  rate=0.99/s statuses={200: 20}
parallel=2                requested=40  rate=1.97/s statuses={200: 40}
parallel=4                requested=60  rate=3.90/s statuses={200: 60}
parallel=8 interval=0.125 requested=100 rate=7.52/s statuses={200: 100}
bulk parallel=4           requested=758 rate=3.88/s statuses={200: 757, 404: 1}   (404 = ai/llms.txt)
full.md HEAD parallel=4   requested=972 rate=3.87/s statuses={200: 972}
API full.md 341 件のストリーム走査（4 並列）: errors=0 elapsed=88s（2 回とも）
```

429 / 503 / Retry-After は**一度も出ていない**。閾値は「8 並列・7.5 req/s より上」としか言えない（brief の段階 1 → 2 → 4 → 8 の上限まで試してエラーなし）。
本番は **4 並列・約 4 req/s** を推奨（この設定で 758 + 972 + 322 リクエストと full.md 341 件の走査 2 回が 404 以外エラーなし）。

## 0-2 混入物と clean_twin.py

### 混入物一覧（22 twin、`python3 -I $A/tools/a_scan_twin_noise.py $S/twins/md/*.md`）

| パターン | 件数 | 例 / 扱い |
| --- | --- | --- |
| trailing_ws | 2436 | うち 1,559 行が末尾ちょうど 2 空白の Markdown 改行（`**Note**  ` 型の見出し 81 行を含む）、509 行が 1 空白。**残す**（2 空白を消すと Note 見出しと本文が結合する） |
| anchor_tag | 426 | `<a name="API_PutObject_RequestSyntax"></a>` → **削除** |
| html_abs_link | 328 | `](https://docs.aws.amazon.com/....html)` → 残す |
| md_relative_link | 249 | `](iam-roles.md)` → `--base-url` で絶対 URL（`.html`）化 |
| goto_sdk_link | 78 | `## See Also` 配下の `docs.aws.amazon.com/goto/...` → `--drop-see-also` で節ごと削除可 |
| other_html_tag | 76 | 表セル内の `<pre>` `<code>` `<br />` → **残す**（本文） |
| tab_separator / tab_heading | 73 / 55 | `------` / `#### [ Python ]` → 残す（タブの構造） |
| leading_blank_lines | 44（22 ファイル全部） | → 削除 |
| tab_char_in_line | 23 | ほぼポリシー JSON の空白列 |
| doubled_bold | 22 | `**** –**` → 残す（原文の表記。意味は変わらない） |
| watermark_ws_in_json | 22 | `"Version":"2012-10-17",\t\t \t \t ` → **削除**（HTML 版に無い） |
| zero_width | 8 | U+200B → **削除** |
| see_also_heading | 7 | 上記 goto リンクの節 |
| image | 5 | 残す（相対パスは `--base-url` 対象外。画像は転記しない運用） |
| constraints_ai | 1 | 0-3 参照 → 既定で削除 |
| moved_stub | 1 | `(moved)` を検出して WARN |
| nav / breadcrumb / did_this_help / json_ld | 0 | twin には存在しない |

### clean_twin.py

`$A/tools/clean_twin.py`（`python3 -I clean_twin.py <in.md> <out.md> [--base-url URL] [--full] [--keep-ai-constraints] [--drop-see-also]`）。
入出力が同じパスなら拒否（exit 1）、入力が HTML（ソフト 404）なら exit 2。コードフェンス内は一切変えない。

```text
$ for f in $S/twins/md/*.md; do python3 -I $A/tools/clean_twin.py "$f" "$S/twins/clean2/$(basename $f)" --base-url "<元URL>" 2>> clean-stats2.txt; done
rc=0: 22 件   （$S/twins/md の .md 22 ページ。同ディレクトリのもう 1 ファイルは CFN の AWS_Lambda/llms.txt で対象外）
$ wc -l $S/twins/md/*.md | tail -1     → 12031 total
$ wc -l $S/twins/clean2/*.md | tail -1 → 11712 total   （統計行は $A/evidence-A/clean-twin-stats.txt）
```

ページ別（抜粋）: PutObject 820 → 777（anchors=96 ai_sections=1）、IAM condition operators 663 → 624（policy_ws=14）、
ECS task_definition_parameters 1360 → 1316（rel_links=35）、cdk hello-world 1504 → 1487（zero_width=8 policy_ws=1）、
cli-configure-files 1144 → 1132（rel_links=55）。

検証:

- 除去後の再スキャン: anchor_tag / leading_blank_lines / watermark_ws_in_json / zero_width / md_relative_link / constraints_ai が **0**。
  html_abs_link（該当行数）は 328 → 570（相対リンクの絶対化分）。
- 全 22 ページで「フェンス行数・表行数（`^\|` と `<t[rdh]`）・タブ見出し数」が除去前後で一致（差分出力 0 件）。
- `--full`: STS API full.md 2701 → 2273 行（full_header_lines=43、anchors=149、`--drop-see-also` で see_also=22）。S3 API full.md 69145 → 64038 行（ai_sections=1）。
- 正規表現内の不可視文字（NBSP / U+200B 等）を `\u` エスケープに書き換えた後に再実行（`$S/twins/clean2`）し、初回出力（`$S/twins/clean`）と `diff -r` で差分 0。
- 異常系: boto3 の HTML（`.md` が HTML を返すもの）→ `ERROR html-not-markdown` exit 2。同一パス → `refuse: in-place edit` exit 1。

## 0-3 「Constraints (AI generated)」

### 実例

1. S3 PutObject（`https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.md`）:
   `## Constraints (AI generated)`（アンカー `PutObject-constraints`）の直後に
   「This content was generated using AI technology that has in-depth knowledge of AWS API operations. [Provide feedback on this content.](https://docs-feedback.aws.amazon.com/...)」
   が入り、「For Encryption parameters / For Object Lock parameters / For Checksum parameters」の箇条書きが続く。
2. 同じ節が S3 API full.md にも出る（`#### Constraints (AI generated)`、S3 full.md の 23333 行目、告知文 2 回）。
   **別 operation の 2 例目は、走査した範囲（API Reference の full.md 341 件 + 第 1 波候補 15 ガイド）には無かった**。brief の「2 例」は満たせず、実在するのは 1 節のみ。
   CLI コマンドリファレンス・その他の User Guide / Developer Guide（約 600 ガイド）は未走査で、そこでの有無は不明。

### 全数走査

```text
$ python3 -I $A/tools/a_scan_ai_sections.py $S/apiref-fullmd.txt $A/ai-constraints-scan.tsv $S/ai-excerpts 4
guides=341 with_ai=1 ai_sections=1 see_also_total=46068 errors=0 elapsed=88s
$ python3 -I $A/tools/a_scan_ai_sections.py $S/apiref-fullmd.txt $A/ai-generated-scan-apiref.tsv $S/ai-excerpts2 4 'generated (using|by|with) (AI|generative AI)|AI[- ]generated|\(AI generated\)'
guides=341 with_ai=8 ai_sections=31 see_also_total=46068 errors=0 elapsed=88s
$ python3 -I $A/tools/a_scan_ai_sections.py $S/wave1-fullmd.txt $A/ai-generated-scan-wave1-guides.tsv $S/ai-excerpts3 4 'generated using AI technology|Constraints \(AI generated\)'
guides=15 with_ai=0 ai_sections=0 see_also_total=22 errors=0 elapsed=4s
```

広い正規表現の 31 件のうち AI 生成の告知は S3 の 2 行（同一節）のみ。残り 29 件は Amazon Q Business・Artifact・Connect・Partner Central・
Resilience Hub・SageMaker の**製品機能としての「AI-generated」**（例: `The AI-generated lead readiness score for this lead.`）で、告知ではない。
第 1 波候補 15 ガイド（IAM UG / S3 UG / Lambda DG / DynamoDB DG / CLI UG / CFN UG・TemplateReference / CDK v2 / JS v3 DG / Rust DG / Bedrock UG /
service-authorization / Identity Center UG / Organizations UG / STS API）の full.md は 0 件。

### 扱いの提案: 転記しない（clean_twin.py の既定で節ごと削除）

- 公式自身が AI 生成と明記し、正確性の保証が他の本文と同列でない。本リポジトリは「公式の記述を verbatim」が前提で、検証されない生成文を一次情報として載せると Codex の誤情報指摘の的になる。
- 出現は API Reference 341 ガイドで 1 節のみ（参考: 同じ full.md 群の `See Also` 節は 46,068。operation とデータ型の両方のページに付く）。落としても網羅性への影響は無い。
- 内容（暗号化・Object Lock・チェックサムのパラメータ制約）は同ページの Request Parameters の記述と重なる。
- 必要になった場合は `--keep-ai-constraints` で残し、ページの `## Notes` に `AI generated (per the official page): ...` と明記する運用を推奨。
- 出現が増えていないかは、追跡時に上記 `a_scan_ai_sections.py` を再実行して確認する（88 秒）。

## 0-4 AWS SDK for JavaScript v3 の API リファレンス

```text
$ gh api repos/aws/aws-sdk-js-v3/releases/latest  → v3.1181.0 (2026-11-30T06:55:38Z)
tag object 687ac3c893f2e63ad063f56745d4fc82138667e9 → commit b4f0e8ebc5d99a6e7297ef6822e5f65523b99455
$ git -C $S/repos/js-v3 ls-tree -d --name-only HEAD clients/ | wc -l   → 453
```

| client | commands | src 行数 | うち commands / models |
| --- | --- | --- | --- |
| client-s3 | 115 | 52,889 | 20,822 / 22,398 |
| client-ec2 | 861 | 291,005 | 106,763 / 110,765 |
| client-sts | 12 | 6,847 | — |

- 一次ソース: タグ `v3.1181.0` の `clients/client-<svc>/src/commands/<Op>Command.ts` の doc comment（`@example` に入出力の完全なスケルトンがある）と
  `src/models/models_*.ts`（型の doc comment は HTML 断片）。sparse clone（`--filter=blob:none --sparse`）で必要 client だけ取れる。
- レンダリング版 `docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/` は Next.js の SPA シェル（本文テキスト 48 字）、`llms.txt` / `.md` は 404。使用しない。
- Developer Guide（`sdk-for-javascript/v3/developer-guide`）は llms 135 ページ、full.md 2,283,985 bytes で twin あり。
- EC2 級の大型 client は 1 client で 29 万行あるため、サービス別スキルは「代表 operation の Command」に絞り、全 command の網羅は part B の API モデル側に寄せる。

その他の SDK / ツールのリファレンス:

- AWS CLI v2 コマンドリファレンス: `.md` twin あり（`cli/latest/reference/sts/assume-role-with-web-identity.md` 200 text/markdown 32,192）。`awscli.amazonaws.com` は docs.aws.amazon.com へリダイレクト。
- CDK API リファレンス: `.md` twin あり（`cdk/api/v2/docs/aws-cdk-lib.aws_s3.Bucket.md` 200 text/markdown 33,930）、ただし `cdk/api/v2/llms.txt` は 404（列挙は別手段が必要）。
- boto3: `docs.aws.amazon.com/boto3/latest/` へ移転済みで HTML のみ（`.md` は `.html` へリダイレクト、llms.txt 404）。
- 「AWS SDK for Python v4」Developer Guide が存在（Developer Preview、サービス別パッケージ例 `aws-sdk-dynamodb`、同期 / 非同期、一部サービスのみ。本番は boto3 が GA）。

## 0-7 AWS SDK for Rust と現行版

```text
$ gh api repos/awslabs/aws-sdk-rust/releases/latest → release-2026-11-30 (2026-11-30T07:10:30Z) 37ef14d9fcec67cf75af3a30f9e7e5f7278c186d
sdk/ のディレクトリ 483（サービス crate 453 + aws-config / aws-credential-types / aws-runtime-api / aws-runtime / aws-sigv4 / aws-types + aws-smithy-* 24）
versions.toml: AwsSdk 453 / SmithyRuntime 31 / AwsRuntime 7、smithy_rs_revision 2f2062aeb062f5d2ff046ad62f2628477d1e7a4b（smithy-rs release-2026-11-24）
aws-config 1.13.4 / aws-sdk-s3 1.163.0 / aws-sdk-sts 1.129.0 / aws-smithy-runtime 1.16.4
docs.rs/aws-sdk-s3/1.163.0/aws_sdk_s3/ 200 78,832 bytes、docs.rs/aws-config/1.13.4/... 200 19,807 bytes（本文あり）
Rust Developer Guide: llms 88 ページ、full.md 999,811 bytes
```

提案: (1) 共通スキル側に aws-config・資格情報プロバイダー・リトライ / タイムアウト・BehaviorVersion・smithy runtime を置き、
(2) サービス別の使い方は各サービススキルの samples に置く。pin は「リリースタグ `release-YYYY-MM-DD` + versions.toml の crate 版 + docs.rs の版付き URL」の 3 点。
シグネチャの根拠は docs.rs の版付きページ（本文取得可）、ガイドは Rust Developer Guide の twin。

現行版（2026-12-01 時点、各 `gh api` / PyPI JSON）:

| 対象 | 版 | 根拠 |
| --- | --- | --- |
| aws-cli v2 | 2.42.7 | tag 13a54b556800945d37f49b0842e03c24dac8c0b2 → commit c6a386c0cc58c14eaf6ac11191ab59afdbc832b7、2026-11-30T06:18:58Z |
| aws-cli v1（PyPI awscli） | 1.46.3 | 2026-11-05 |
| boto3 | 1.44.15 | PyPI 2026-11-30T07:28:21、tag SHA 561161b3a8f0a7ba2a6f62c51eee33579d66c39d |
| botocore | 1.44.15 | PyPI 2026-11-30T07:28:14、tag SHA 5fcd9d76a0711fdd02f93b0a402971921fdc2d9d |
| aws-sdk-js-v3 | v3.1181.0 | commit b4f0e8ebc5d99a6e7297ef6822e5f65523b99455 |
| aws-sdk-rust | release-2026-11-30 | 37ef14d9fcec67cf75af3a30f9e7e5f7278c186d |
| aws-cdk | v2.278.0 | 2026-11-20T20:38:21Z、56ba5621b6bcba98b89f67a5b022bcbd372e6215 |

boto3 / botocore / aws-cli / aws-sdk-js-v3 / aws-sdk-rust はほぼ毎日リリースされるため、pin は「スキル作成日のタグ」で固定し追従は `/update-skill` に任せる。

## 0-10 3 ツールでの導入確認手順（動作した）

`T=$S/install-test`。HOME・CLAUDE_CONFIG_DIR・CODEX_HOME・XDG_*・npm キャッシュを全部 $T に向ける。
**実環境では CODEX_HOME が別パスに設定済みなので、明示的に上書きしないと Codex の設定に漏れる。**

実行した形（各コマンドに `env VAR=...` を直書き。変数 1 つに詰めて `env $ENV` とすると zsh では単語分割されず失敗する）:

```bash
touch $T/marker
cd $T/proj && env HOME=$T/home CLAUDE_CONFIG_DIR=$T/claude-config CODEX_HOME=$T/home/.codex \
  XDG_CONFIG_HOME=$T/xdg-config XDG_DATA_HOME=$T/xdg-data XDG_CACHE_HOME=$T/xdg-cache XDG_STATE_HOME=$T/xdg-state \
  npm_config_cache=$T/npm-cache DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills add $R --skill vitest -a claude-code -a codex -a opencode -y          # -g は使わない
cd $T/proj-list && env <同じ変数> npx -y skills add $R --list
cd $T/proj && env HOME=$T/home CODEX_HOME=$T/home/.codex <XDG_* 同じ> codex debug prompt-input > $T/codex-prompt.json
cd $T/proj && (env HOME=$T/home <XDG_* 同じ> OPENCODE_SERVER_PASSWORD=x OPENCODE_DISABLE_AUTOUPDATE=1 \
  opencode serve --hostname 127.0.0.1 --port 47123 > $T/opencode-serve.log 2>&1 &)
for i in 1 2 3 4 5 6 7 8 9 10; do sleep 2; out=$(curl -s -u 'opencode:x' http://127.0.0.1:47123/api/skill); [ -n "$out" ] && [ "$out" != "[]" ] && break; done
echo "$out" > $T/opencode-skill.json
pkill -f 'opencode serve --hostname 127.0.0.1 --port 47123'
find <各設定ディレクトリ> -newer $T/marker | wc -l     # 漏れ確認
```

`<同じ変数>` は 1 行目と同じ `VAR=...` 列、`<XDG_* 同じ>` は `XDG_CONFIG_HOME` / `XDG_DATA_HOME` / `XDG_CACHE_HOME` / `XDG_STATE_HOME` の 4 つの省略表記（実行時は全部書いた）。スクリプト化するなら bash / zsh 共通の配列
`E=(HOME=$T/home ...); env "${E[@]}" npx ...` にする（この配列形は未実行）。

結果:

- install: exit 0。`./.agents/skills/vitest`（universal: Codex, OpenCode）と `.claude/skills/vitest -> ../../.agents/skills/vitest`、`skills-lock.json` を作成。
- list: exit 0、`Found 188 skills`。
- Codex 0.170.0: `codex debug prompt-input` exit 0。スキル行は `- <name>: <desc> (file: r1/vitest/SKILL.md)` 形式。組み込みは imagegen / openai-docs / skill-creator / skill-installer。
- OpenCode v2.2.7: `/api/skill` は `{location, data[]}`（制御文字を含むため `json.loads(..., strict=False)`）。組み込み id は opencode / report / browser。vitest は `.agents/skills/vitest/SKILL.md` から読まれ description 391 字。
- 漏れ確認: CLAUDE_CONFIG_DIR・CODEX_HOME の実パス、`~/.agents`・`~/.claude`・`~/.codex`・`~/.config/opencode`・`~/.local/share/opencode`・`~/.cache/opencode`・`~/.npm/_npx`、
  `$R/.agents`・`$R/.claude/skills` のいずれも marker より新しいファイル 0 件。`$R`（`_/` と `.git` を除く）も 0 件。

AWS スキルでは `--skill vitest` を新スキル名に替えるだけで同じ手順が使える。名前の衝突確認対象は Codex 4 件・OpenCode 3 件の組み込み ID。

## 境界スキル（Phase 4-3 の距離線）

```text
$ ls $R/skills | wc -l → 188
$ python3 -I $A/tools/a_boundary_grep.py $R/skills $A/boundary.tsv $A/boundary-summary.txt
rows=1547 specific_rows=976 skills=88
rows_total=1547 rows_specific=976 skills_with_specific=88 files_with_specific=724 hits_specific=2667
```

話題別（hits / files）: bedrock 660/249、s3 682/230、iam-sts-oidc 137/54、rds-aurora 124/34、eks 122/54、lambda 112/49、ec2 106/41、ecr-ecs 100/41、
aws-sdk 99/50、aws-cli 80/33、boto3 56/24、cloudfront 28/13、elasticache-memorydb 28/9、sqs-sns 25/15、dynamodb 24/11、cfn-cdk 6/3、
other-aws-services 278/66、aws-general（裸の「AWS」）1777/571。

スキル別上位（hits / files、`grep '^## ' $A/boundary-summary.txt | head -14`）: cloudflare-storage 337/48、anthropic-claude-code-deploy 236/37、
gcp-hybrid-migration 235/21、gcp-storage 130/27、gcp-bigquery 98/27、supabase 91/23、anthropic-admin-platform 88/29、openai-codex 83/19、
anthropic-claude-code 71/18、gcp-messaging-workflows 71/9、gcp-gke 65/18、gcp-compute 63/7、anthropic-api-core 62/28、anthropic-models-sdks 61/22。

距離線の候補（`$A/boundary-candidates.tsv`、116 行 / 40 スキル）: 「ファイル名に AWS 製品名を含む」または「AWS 固有語 8 回以上」のページ。
誤検出スキルは除外済み（`grep -rhoE '.{0,40}\b(ECS|SNS|SQS|aws-sdk|@aws-sdk/[a-z-]+)\b.{0,30}' $R/skills/<skill>` で確認）:
apple-spatial `Component・System による ECS 設計`・react-three-fiber `` `miniplex` - ECS (entity management system) ``（Entity Component System）、
chakra-ui `SNS通知種別`・fandhe-frontend `SNS アイコンのリンク`（ソーシャルメディア）、syncpack `` `["@aws-sdk/**"]` ``（パッケージ名の例）。

### 提案: 双方向の距離線を置くページ（AWS が主題のページ）

| スキル | ページ |
| --- | --- |
| cloudflare-storage | `r2/s3-*`（presigned-urls / extensions / conditional-operations / api-compatibility / temporary-credentials）、`r2/get-started-s3.md`、`r2/data-migration-{sippy,super-slurper}.md`、`samples/r2-s3-*`（aws-sdk-js-v3 / boto3 / aws-cli / aws4fetch / auth-tokens）、`scripts/r2-s3-clients.md` |
| anthropic-claude-code-deploy | `cloud-platforms/amazon-bedrock.md`、`cloud-platforms/claude-platform-on-aws.md`、`apps-gateway/claude-apps-gateway-on-aws.md`、`samples/github-actions-bedrock-vertex.md` |
| anthropic-api-core | `platforms/claude-in-amazon-bedrock.md`、`platforms/claude-on-amazon-bedrock-legacy.md`、`platforms/claude-platform-on-aws.md`、`api-basics/claude-platform-on-aws-iam-actions.md` |
| anthropic-admin-platform | `auth-access/wif-aws.md`、`compliance-security/cmek-aws-kms.md`、`cmek-aws-kms-workspaces.md`、`cmek-claude-platform-on-aws.md` |
| openai-platform-ops / openai-agents / openai-codex | `administration/wif-aws.md` / `agents-api/provider-aws.md` / `config/amazon-bedrock.md`・`administration/bedrock-through-litellm.md` |
| vercel-ai-sdk / cloudflare-ai / hermes-agent / opencode-usage | `providers/amazon-bedrock.md` / `ai-gateway/usage-providers-anthropic-bedrock-vertex-gemini.md` / `guides/aws-bedrock.md` / `agents-models/provider-bedrock-vertex.md` |
| hono / fastify / uv | `getting-started/aws-lambda.md`・`lambda-edge.md` / `samples/serverless-lambda.md` / `integrations/aws-lambda.md` |
| github-docs / better-auth / drizzle / bullmq / docker | `samples/oidc-aws-deploy.md` / `authentication/social-cognito.md` / `connect/connect-aws-data-api-pg.md` / `redis-hosting/aws-{elasticache,memorydb}.md` / `log-driver-awslogs.md`・`cache-backend-s3.md` |
| supabase / cloudflare-sandbox-containers | `storage/s3-protocol.md` / `sandbox/s3-mount-api.md` |
| gcp-*（手書きページのみ） | gcp-hybrid-migration `aws-migration-ec2-eks-discovery/*`（6）、gcp-architecture `migration-from-aws-get-started.md`、gcp-gke `gke-multicloud/{attach-cluster-eks,aws-docs,aws-architecture}.md`、gcp-storage `cloud-storage-basics/interoperability.md`・`storage-transfer/create-transfers.md`、gcp-bigquery `omni-introduction.md`、gcp-foundation `wif-other-clouds-and-kubernetes.md`、gcp-messaging-workflows `create-amazon-msk-import-topic.md`、gcp-databases-relational `database-migration/{overview,configure-source-database}.md` |

距離線を**置かない**: gcp-* の機械生成ページ（`rest-schemas/` `gcloud/`、例 gcp-storage transfer-jobs-create、gcp-compute oracle-database goldengate）—
生成器の出力で手書きしないため、スキルの SKILL.md「他スキルとの使い分け」で足りる。言及だけのページ（anthropic-claude-code `settings/env-vars.md`・`model-config.md`、
anthropic-models-sdks `pricing.md` 等）も per-page は不要で、SKILL.md の使い分け節に 1 行置く程度。最終判断は Phase 4-3 で各ページを読んで行う（本表はファイル名と出現回数による機械抽出）。

## 未解決の質問

1. **AWS SDK for Python v4（Developer Preview）を aws-sdk-python スキルの範囲に入れるか**。boto3 は HTML のみで twin が無い（取得は HTML → 変換か GitHub の rst ソースが必要）。
2. **CloudFormation TemplateReference の列挙**: 第 3 階層 llms（271 件・13,061 ページ）を全件取るか、Phase 2 の対象リソース型だけに絞るか。
3. **ページ単位 twin と full.md のどちらを一次取得単位にするか**: 本書の提案は「転記は per-page twin、網羅検査は full.md」。
4. full.md が無い 5 ガイド（ECS ベストプラクティス等）は per-page twin のみで扱ってよいか。
5. 429 が 8 並列まで出なかったため、本番で 8 並列に上げてよいか（本書は 4 並列を推奨）。
6. 距離線の候補表（上記）と、gcp-* の機械生成ページを対象外にする方針の確認。
7. **twin で落ちる Note / Important / Warning ラベル（158 件中 87 件）の扱い**。案 (a) 本文は全件残るので twin のまま転記しラベルは諦める、
   (b) Important / Warning（落ちるのは計 10 件）だけ HTML 版で確認して `**Important**` を補い Notes に `Adapted` を記録する、
   (c) clean_twin.py に HTML 版から ラベルを復元する処理を足す（HTML も取得するので取得量が約 2 倍）。本書は (b) を推奨。

## 作成したファイル

durable（`$A`）:

- `phase0-A.md`（本書）、`guides.tsv`（978 行）、`guides-raw.tsv`（978 行）、`boundary.tsv`（1,547 行）、`boundary-summary.txt`、`boundary-candidates.tsv`（116 行）、
  `ratelimit-log.tsv`、`fullmd-head.tsv`（972 行）、`sub-llms-log.tsv`、`twin-sample-log.tsv`、`fullmd-sample-log.tsv`、`a-case-override.tsv`、
  `ai-constraints-scan.tsv`（341 行）、`ai-generated-scan-apiref.tsv`（341 行）、`ai-generated-scan-wave1-guides.tsv`（15 行）、`note-parity.tsv`（158 行）
- `evidence-A/`（scratch からのコピー）: `clean-twin-stats.txt`（clean_twin.py の 22 ページ分の統計行）、`PutObject.before.md` / `PutObject.after.md`（除去前後）、
  `s3-api-ai-constraints-excerpt.txt`（S3 API full.md の AI 生成節の抜粋）
- `tools/`: `clean_twin.py`、`parse_root_llms.py`、`a_fetch_urls.py`、`a_build_guides_tsv.py`、`a_scan_twin_noise.py`、`a_scan_ai_sections.py`、`a_boundary_grep.py`、`a_note_parity.py`

scratch（`$S`、残置。不要なら手動で整理）: `llms/`（ルート + ガイド 976 + case1/2 + sub 321）、`twins/{md,html,md-ai,clean}`、`fullmd/`（API full.md 11）、
`ai-excerpts{,2,3}/`、`probe/`、`repos/js-v3`（sparse clone）、`rust-sdk-dirs.txt`、`rust-versions.toml`、`install-test/`、各 URL リスト。

注意: `$A/tools/fetch_list.py` は当初 part A が作ったが、part B が同名ファイルで上書きした。part B 版をそのまま残し、part A は `a_fetch_urls.py` を使った。
`$A/tools/__pycache__/` が生成されている（削除はしていない）。
