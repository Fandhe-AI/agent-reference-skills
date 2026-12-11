`report-regen.md` は書いていません。サブエージェントからの報告ファイルの書き込みがツールに拒否されたためで（「Subagents should return findings as text」）、以下の全文を main 側で `$G/durable/leftovers/report-regen.md` に保存してください。

# regen 報告（計測のみ。PR・push・commit なし、`$R` での git 実行なし、ファイル削除なし）

## 要約
- **環境:** 生成に要るものは揃っています。gcloud は 593.0.0、help は 22,786 件、prevhelp は 1,314 件で、不足は 5 件から 0 件になりました。
- **基準合わせ:** 最新規則の 5 スキルと device-run は、現行の生成器で再生成すると main との差分が 0 です。生成器の変更は要りません。
- **esc のバグ:** apigee-2.md の 4 行で再現しました。修正案 gm2 で往復検査が NG×4 から ok×4 になります。波及は rest / rest-schemas の 33 ファイル・66 行で、IAM は 0 ファイルです。
- **全再生成（A1）:** 3,539 ファイルが変わり、+313,505 / −183,275 行、差分は 59,595 KB です。PR は 253 本（difflib、git diff では 250 本）の見込みです。
- **実際の後退:** 30 ファイルあります（内訳は 4-4）。生成器の HELP_TEXT_FIXES / WARN 等で直してから投入すべきです。
- **検査:** check_gcp_skills は 0 件、check_gcp_coverage は欠落 0、markdownlint は 0 件です。secret_gate は REVIEW 28 件で、値は表示していません。28 件は目視が必要です。
- `$G` の生成器は変更していないので、バックアップはありません。

W = `<SCRATCH>/gcp-left/regen`

## 1. 環境
- `bin/gx.sh version` の出力は Google Cloud SDK 593.0.0 です。venv2 の grpcio は 1.85.1 です。
- help を `$W/help` に再生成しました（`find -type f | wc -l` = 22,786）。
- prevhelp-all は 1,314 件です。durable からのコピーが 274 件、本日 SDK 593.0.0 の `--help` から生成したものが 1,040 件です。
- `GCP_PREVHELP` の不足は 5 件から 0 件になりました。
- help 日付は main と同じにしました（古いスキルは 2026-11-14）。古いスキルの prevhelp 日付は 2026-12-01 です（`bin/skills.tsv` の 3 列目）。

## 2. 基準合わせ
- 対象は gcp-api-management / gcp-apigee / gcp-apigee-ops / gcp-hybrid-migration / gcp-vmware-engine と、gcp-devops の device-run です。
- 手順は gen_machine → add_preview_examples → add_runnable → add_options_table ×2 → gcloud_readme_counts です。
- 結果は main の clone（HEAD 1a9863ec、`mainsnap/` に `git archive`）との diff が 0 ファイルでした。生成器に入っていない手直しはありません。

## 3. esc() の `\!` `\-` 落ち
- **再現箇所:** `skills/gcp-apigee/references/rest/apigee/apigee-2.md` の 1599 / 1608 / 1616 / 1638 行です。
- **往復検査（`tools/esc_test.py`）:** 現行の生成器は NG×4、gm2 は ok×4 です。
- **修正案:** `$W/esc-fix.diff`（`$G/gen_machine.py` との差分）です。IAM の説明は取得済みの twin がエスケープ済みなので `raw=False` にしています。
  ```
  43c43  def esc(s): → def esc(s, raw=True):
  72: part = re.sub(r'\\(?=[!-/:-@\[-^{}~])' if raw else r'\\(?=[\[\]])', r'\\\\', part) …
  cell(s, raw=True): return esc(..., raw)
  gen_iam: cell(desc, raw=False), cell(warn, raw=False)
  ```
- **波及（E2 と A0 の比較）:** 33 ファイル・66 行で、rest / rest-schemas のみ、IAM は 0 ファイルです。
  - 変わるエスケープは `\"` 96、`\&` 27、`\\d` 12、`\-` 11 などです。
  - 副作用として、`Shebang_\(Unix\)` の表示が `\(Unix\)` になります。
  - 33 ファイルへの markdownlint は 0 件でした。
- 初版の修正（gm/）は IAM の `\&` を 8 ファイルで二重にしたため、gm2 で直しました。

## 4. 全 gcp-* の再生成（A1 = 既定モード。gen_sqlref の 276 ページと gcp-services-index は対象外）

### 4-1. スキル別（`tools/measure.py`、difflib で mainsnap と A1 を比較）
| skill | files | +lines | −lines | diff KB | gcloud/rest/rest-schemas/iam |
|---|---|---|---|---|---|
| gcp-agent-platform | 94 | 5,706 | 5,436 | 2,140 | 43/17/34/0 |
| gcp-agent-platform-ml | 2 | 4 | 4 | 5 | 0/2/0/0 |
| gcp-agent-search | 22 | 1,310 | 1,237 | 699 | 0/4/13/5 |
| gcp-ai-apis | 2 | 4 | 3 | 6 | 1/0/1/0 |
| gcp-bigquery | 81 | 2,556 | 727 | 782 | 38/9/17/17 |
| gcp-cli | 60 | 1,332 | 430 | 280 | 58/1/1/0 |
| gcp-compute | 719 | 60,501 | 33,476 | 12,812 | 647/19/27/26 |
| gcp-data-pipelines | 30 | 36 | 42 | 84 | 22/8/0/0 |
| gcp-databases-nosql | 149 | 12,407 | 7,473 | 2,162 | 124/5/13/7 |
| gcp-databases-relational | 134 | 14,305 | 7,875 | 2,436 | 108/6/13/7 |
| gcp-devops | 274 | 24,793 | 13,853 | 4,281 | 232/9/17/16 |
| gcp-foundation | 406 | 40,842 | 26,485 | 7,931 | 250/41/52/63 |
| gcp-gemini-enterprise-cx | 10 | 97 | 84 | 115 | 0/4/6/0 |
| gcp-gke | 374 | 20,821 | 9,521 | 3,962 | 331/4/12/27 |
| gcp-iac | 31 | 3,912 | 2,223 | 680 | 16/5/5/5 |
| gcp-integration | 16 | 7,976 | 6,164 | 1,048 | 0/3/8/5 |
| gcp-knowledge-catalog | 81 | 8,271 | 5,098 | 1,515 | 68/3/5/5 |
| gcp-messaging-workflows | 87 | 8,551 | 5,173 | 1,452 | 63/8/10/6 |
| gcp-networking | 263 | 26,269 | 14,274 | 4,710 | 211/16/20/16 |
| gcp-observability | 74 | 9,275 | 5,893 | 1,760 | 46/10/7/11 |
| gcp-run | 185 | 13,854 | 7,021 | 2,545 | 151/8/15/11 |
| gcp-security | 186 | 21,102 | 12,369 | 3,626 | 129/19/22/16 |
| gcp-security-compliance | 100 | 15,698 | 11,027 | 2,183 | 53/10/12/25 |
| gcp-storage | 159 | 13,883 | 7,387 | 2,382 | 127/7/12/13 |
| **合計** | **3,539** | **313,505** | **183,275** | **59,595** | |

この表にないスキル（apigee 系・hybrid-migration・vmware-engine・dialogflow・media-apis・sdp-fraud-defense・api-management）は差分 0 です。

**状態の内訳:** 変更 3,532、追加 5、削除 2 です。
- 追加は compute-15.md、bigtableadmin-1 / -2、cloudidentity-1 / -2 です。
- 削除は bigtableadmin.md（1,591 行）と cloudidentity.md（1,660 行）で、ページ分割によるものです。

**git numstat（clone、ブランチ `regen-measure-A1`、未コミット）:** +268,085 / −139,361 です（変更 3,532、未追跡 5）。この数字には削除 2 ファイル分の 3,251 行が入っていません。clone にはこの 2 ファイルが残っています。

**カテゴリ別:**
| category | files | +lines | −lines | KB |
|---|---|---|---|---|
| gcloud | 2,718 | 98,455 | 19,155 | 20,766 |
| rest | 218 | 86,008 | 70,303 | 16,091 |
| rest-schemas | 322 | 126,789 | 92,149 | 21,041 |
| iam | 281 | 2,253 | 1,668 | 1,698 |

**段階別（前段までの累積）:**
| 段階 | files | +lines | −lines |
|---|---|---|---|
| A0（gen_machine のみ） | 2,378 | 223,348 | 203,158 |
| + ape | 2,752 | 235,371 | 202,082 |
| + ar | 3,226 | 259,917 | 193,096 |
| + aot ×2 | 3,543 | 313,505 | 183,275 |
| + rc（= A1） | 3,539 | 313,505 | 183,275 |

### 4-2. 差分の種類別（`tools/types.py`。マーカー文字列の出現で数えています）
| 種類 | files | 追加 | 削除 |
|---|---|---|---|
| REST の表を Options へ移す | 146 | 146 | 0 |
| Example request（HTTP 要求行） | 148 | 148 | 0 |
| Format for this method（pathform 以外の書式注記） | 133 | 4,294 | 0 |
| pageToken / nextPageToken | 75 | 441 | 2 |
| 非推奨の移行先句 | 123 | 675 | 2 |
| Corrected from the Discovery document | 141 | 426 | 1 |
| Source inconsistency | 146 | 148 | 0 |
| `--project=PROJECT_ID`（default モード） | 1,830 | 10,267 | 8 |
| gcloud の Options 表 | 2,563 | 2,563 | 0 |
| ape の EXAMPLES（beta / alpha のみのコマンド） | 420 | 420 | 0 |
| SYNOPSIS からの最小の例 | 206 | 419 | 1 |
| _mail_fix | 30 | 172 | 19 |
| Removed from（例の削除） | 35 | 35 | 0 |
| 変更前に確認する例（checking before a change） | 645 | 645 | 0 |
| Deprecated の引用 | 2 | 2 | 0 |
| 引数内の折り返しをその場で結合する（wraps lines） | 339 | 812 | 0 |
| 別ブロックの runnable form | 0 | 0 | 348 |
| SYNOPSIS の location / region の補完 | 221 | 473 | 1 |

その他の種類:
- **MIDLINE_EX:** 入力側の該当は 60 ページ・102 か所で、main で未分割が 40 ページ、A1 では 0 です。
- **HELP_TEXT_FIXES:** 対象は 53 ページで、すべて新しいスキルです。main と差があるのは 16 ページです（agent-platform 13、data-pipelines 3）。
- **定型マーカーの総数（main → A1）:**
  - Corrected 3,193 → 6,403
  - Adapted 2,886 → 6,623
  - Removed 126 → 161
  - Source inconsistency 133 → 281
  - Caution 110 → 102

### 4-3. 後退の点検（`tools/regress.py` → `tools/regress2.py`）
**対象:** main にあって A1 の同じファイルから消えた定型行は 645 行です（Adapted 600、Corrected 34、Caution 8、Source inconsistency 2、Added 1）。

**1 段目:** main の行のバッククォート内のトークン（4 字以上）が、A1 の同じファイルの Notes / Adapted / Caution / Corrected 行にあるかで分けました。
- 書き換え: 69 行（Adapted 39、Corrected 28、Source 2）
- トークンが見つからない: 226 行（Adapted 211、Corrected 6、Caution 8、Added 1）
- トークンなし: 350 行（Adapted 350）

**2 段目:** 1 段目で残った 576 行のうち、runnable form と折り返しの行（551 行）をファイル単位で判定しました。
- 484 行: A1 の同じファイルに引数内の折り返しをその場で結合した旨の注記（「wraps some example lines inside an argument」）があります。新しい規則への置き換えです。
- 28 行: A1 の同じファイルに runnable form が残っています。
- 39 行（17 ファイル）: 置き換え先がありません。後退です（下の (d)）。

判定はファイル単位なので、1 例ごとに置き換えを確かめてはいません。

**残りの 25 行は個別に確認しました。**

**後退ではないもの:**
- bigtableadmin.md の Corrected 4 行は bigtableadmin-1.md へ移りました（4 件）。cloudidentity.md の 1 行は cloudidentity-1.md へ移りました。
- discoveryengine-6 の Added（`reconciliationMode` の FULL）は、ページ分割で discoveryengine-3 / -7 / -10 へ移りました。
- iap-tcp-dest-groups の「`==` の二重」の Corrected は、A1 で `set-iam-policy` の例自体が削除されたので不要になりました。A1 に「Removed from the official examples」が 1 件あります。
- compute の backend-buckets / network-firewall-policies の set-iam-policy は、単数形が複数形になっただけです。
- orchestration-pipelines-delete の最小の例の削除は、新しい規則によるものです。SYNOPSIS が `(--environment | --runner)` の選択で、対象を決められないので例を作りません（A1 の Notes は「No example (not in the official docs)」）。
- data-pipelines の「Corrected (IAM policy examples)」は main・A1 とも 17 ファイル 36 行で、書き換えのみです。
- compute-migration-image-imports、spanner-instances-move、iam-workforce-pools-providers-create/update-oidc は、A1 にも同じ注記があります。

**実際の後退（30 ファイル）:**
- (a) compute の 7 ファイルで、`<path-to-file>` の Caution 8 行が消えました。
  - 対象: compute-instances-export、instances-update-from-file、instance-templates-3（2 行）、forwarding-rules-import、forwarding-rules-export、network-firewall-policies-import-rules、network-firewall-policies-export-rules
- (b) compute の 3 ファイルで、山括弧のプレースホルダーが元に戻ります。
  - 対象: health-sources、health-aggregation-policies、composite-health-checks
- (c) agent-platform の 3 ファイル（ai-tensorboards、ai-tensorboard-runs、ai-tensorboard-experiments）で、`--labels` の繰り返しを 1 つにまとめる処理と注記が消えました。
  - 「merges the repeated flag」の注記は main で 3 件、A1 で 0 件です。
  - `--display-name=DISPLAY_NAME` の出現は、ai-tensorboards が 14 → 13、ai-tensorboard-runs が 10 → 9 に減りました。
  - ai-tensorboard-runs の beta create の例（A1 の 40〜45 行）には、SYNOPSIS で必須の `--display-name` がありません。
  - 該当コードは add_runnable.py 3573 行の `if not _open_quote(...) and not NARROW:` と、5038 行以降の HELP_TEXT_FIXES `'ai-tensorboards.md'` です。A1 でこれらが効かなかった原因は未確認です。
- (d) 17 ファイルで、引用符の中で折り返された例の runnable form が消え、help 側にも結合がありません。
  - 内訳: compute 2、foundation 2、knowledge-catalog 1、networking 7、observability 2、run 3
  - 一覧: `$W/regress-real.tsv`
  - 目視した例:
    - run-jobs-logs: `--log-filter='… AND` と次の行の `timestamp…'`
    - multicloud-data-transfer-configs-create: A1 の 33 行目が `… configs \        create …` で、行の途中に `\` があります。
    - compute-instances-list: `--format="table(…`
- **提案:** (a)〜(d) は add_runnable の HELP_TEXT_FIXES / PAGE_NOTES / WARN、または runnable form の生成条件を直してから投入してください。
- **未点検:** regress2 で書き換えと判定した 69 行は、トークンが一致しただけで意味の同一性までは見ていません。

### 4-4. 差分を全行は読んでいないスキル
- **cx（10 ファイル）:** 集計で、Discovery の `view` 説明等の差し替えと、Base URL / Source / go-link 注記の追加でした。後退はありません。
- **data-pipelines（30 ファイル）:** 集計で、IAM の Corrected の書き換え、`--project=PROJECT_ID` 3 行、Base URL 行でした。
- **全行を読んだもの:** ai-apis と agent-platform-ml だけです。
- **agent-search と agent-platform:** 集計のみです（agent-platform は (c) を個別に確認）。

### 4-5. default / narrow
- main の古いスキルは、default モードと narrow モードが混在しています。例として compute-instances-export は default の `PROJECT_ID` 形、gcp-run の tasks-queues-1 は narrow です。
- 下の表は「names the target project」マーカーを含む gcloud ページ数です（main → A1）。

| skill | pages | main | A1 |
|---|---|---|---|
| gcp-agent-platform | 99 | 52 | 52 |
| gcp-agent-platform-ml | 13 | 12 | 12 |
| gcp-ai-apis | 25 | 22 | 22 |
| gcp-api-management | 43 | 33 | 33 |
| gcp-apigee | 9 | 4 | 4 |
| gcp-bigquery | 38 | 16 | 25 |
| gcp-cli | 67 | 0 | 36 |
| gcp-compute | 647 | 229 | 377 |
| gcp-data-pipelines | 143 | 96 | 96 |
| gcp-databases-nosql | 124 | 12 | 91 |
| gcp-databases-relational | 107 | 30 | 70 |
| gcp-devops | 235 | 13 | 179 |
| gcp-dialogflow | 3 | 3 | 3 |
| gcp-foundation | 251 | 0 | 172 |
| gcp-gke | 330 | 0 | 245 |
| gcp-hybrid-migration | 4 | 3 | 3 |
| gcp-iac | 16 | 0 | 7 |
| gcp-knowledge-catalog | 67 | 0 | 40 |
| gcp-media-apis | 3 | 2 | 2 |
| gcp-messaging-workflows | 63 | 0 | 34 |
| gcp-networking | 211 | 0 | 165 |
| gcp-observability | 46 | 0 | 24 |
| gcp-run | 147 | 0 | 89 |
| gcp-sdp-fraud-defense | 8 | 7 | 7 |
| gcp-security | 126 | 0 | 82 |
| gcp-security-compliance | 52 | 0 | 34 |
| gcp-storage | 126 | 0 | 96 |
| gcp-vmware-engine | 28 | 22 | 22 |

- T_N と T_N0 は、main の状態に関係なく古いスキルを最初から narrow で作った場合の参考値です。出荷を想定した案ではありません。
  - T_N: 3,503 ファイル、+283,357 / −181,603 行、228 本
  - T_N0（ape / aot を省く）: 1,979 ファイル、+218,271 / −180,747 行、183 本
- T_N0 で main から消える内容は `--project` 710 行、runnable の bash ブロック 584、Adapted 419、Deprecated 127 です。これは `tools/sigs.py` の 8 スキルの集計で、bigquery は誤記で 0 件だったため含みません。

### 4-6. pathform
- `_PF_BT_APIS` の 10 API に限ったまま再生成しました。
- 全 API で有効にした比較用（gm3 / E3）では 18 ファイル、Corrected が 134 行（134 メソッド）増えます。
- CLAUDE.md の「149 件」との差の原因は不明です。

## 5. out/gcp-devops
- device-run 以外で main と差があるのは 25 ファイルです（台帳は 26 件。1 件の差の原因は未確認）。
  - 内訳: artifacts 4、apphub 3、design-center 1、deploy 11、source 1、builds 2、source-manager 2、rest-schemas の saasservicemgmt 1
- 25 ファイルとも out・main・A1 の 3 者が互いに異なるので、A1 の再生成で置き換わります。out 側は不要です。

## 6. PR 本数の見積もり（`tools/pack_diff.py`。pr_plan.py と同じ単位規則で、重さは max(差分行/4,500, 差分バイト/340,000)）
- **合計:** difflib で 253 本、git diff で 250 本です。
- **スキル別（difflib / git）:**
  - agent-platform 10、agent-platform-ml 1、agent-search 3、ai-apis 1、bigquery 3、cli 1
  - compute 47、data-pipelines 1、databases-nosql 10/9、databases-relational 10、devops 20、foundation 31/30
  - gemini-enterprise-cx 1、gke 16、iac 3、integration 5、knowledge-catalog 9、messaging-workflows 5
  - networking 20、observability 7、run 11、security 15、security-compliance 12/11、storage 11
- **分けて投入する場合（計 261 本。分けて詰める分 253 本より多い）:**
  - REST / IAM のみ（rest + rest-schemas + iam）: 821 ファイル、169 本
  - gcloud のみ: 2,718 ファイル、92 本
- **単独で上限を超えるファイル:**
  - difflib では 1 件です（compute の rest-schemas compute-2.md、差分 415,511 B）。
  - git diff では compute の 13 件です（rest の compute-2 / 5 / 6 / 7 / 8 / 9 / 10 / 11、rest-schemas の compute-6 / 8 / 9 / 12 / 13、346〜400 KB）。一部は Bugbot の目安の約 380KB を超えます。

**検査（clone に A1 を置いた木。旧 bigtableadmin.md / cloudidentity.md の 2 ファイルが残ったまま）:**
- check_gcp_skills.py: exit 0、36 スキル、指摘 0
- check_gcp_coverage.py: 36/36 で exit 0、欠落 0
- markdownlint-cli2 v0.24.2: 「Linting 4528 files」、0 件。4528 には旧 2 ファイルを含みます。
- secret_gate.py: exit 1、hits 145、プレースホルダー以外の REVIEW 28 件。値は表示していません。28 件の内訳（トークンが同じ文字列で見つかるか）:

  | 区分 | 件数 |
  |---|---|
  | HEAD の同じファイルと help / prevhelp の両方にある | 17 |
  | HEAD の同じファイルと Discovery にある | 1 |
  | HEAD にはなく help / prevhelp にある | 2 |
  | HEAD・help・Discovery のいずれにもない | 7 |
  | トークンを取り出せない（iam.md 1827 行、表のセル） | 1 |

  - どこにもない 7 件は、builds-triggers-create-2 の 499 / 510 / 694 / 704 行、builds-triggers-update-2 の 834 行、managed-kafka-connect-clusters の 471 / 633 行です。
  - 7 件とも `--secret=` の値で、`projects/` 始まり・`secrets/` を含み・`PROJECT_ID` を含む 48 字でした。Secret Manager のリソース名で、秘密の値ではないと判断しています。
  - 28 件とも目視確認が必要です。

## 作成したファイル（すべて W 配下）
- **スクリプト:**
  - `bin/gx.sh`、`bin/fetch_one.sh`、`bin/fetch_one2.sh`、`bin/gen_all.sh`、`bin/post_all.sh`、`bin/post2.sh`、`bin/skills.tsv`
  - `tools/measure.py`、`bycat.py`、`sigs.py`、`regress.py`、`regress2.py`、`types.py`、`pack_diff.py`、`gitmeasure.py`、`esc_test.py`
- **生成器のコピー:** `gm/`（esc 初版）、`gm2/`（esc 修正案）、`gm3/`（pathform を全 API で有効）
- **ツリー:**
  - A0、A1、T_ape、T_ar、T_aot、T_A、T_N、T_N0、E0、E1、E2、E3
  - `mainsnap/`
  - `clone/`（ブランチ `regen-measure-A1`、未コミット）
- **結果:**
  - `measure-*.json`（`measure-A1-restiam.json` / `measure-A1-gcloud.json` を含む）、`pack-*.md`、`types-A1.md`
  - `regress-A1.tsv`、`regress2.txt`、`regress-real.tsv`、`step5.tsv`、`secret-review.lst`
  - `esc-fix.diff`、`esc-files.lst`、`chk-skills.log`、`chk-cov.log`、`mdlint-A1.log`

## 不要になったもの（削除していません）
- W 配下の次のもの:
  - `A/`、`A.log/`
  - A2、N、N0、S_ape、S_ar、S_aot とそれぞれのログ（相対パスの誤りで A0 と同一になったもの）
  - T_A（A1 と同一）、E0、E1、`gm/`、`pvtest/`、`base*/`
- `$G/out/gcp-devops` の 25 ファイル。
- 将来の PR で main から外すもの: `skills/gcp-databases-nosql/references/rest-schemas/bigtableadmin/bigtableadmin.md` と `skills/gcp-foundation/references/rest-schemas/cloudidentity/cloudidentity.md`（ページ分割で置き換わる）。

## 付録: 主要スクリプト
（`bin/post2.sh` は前の出力に全文があるので、ここでは要点だけです。`STAGES` / `NARROWSET` / `NAPEAOT` を受け、スキルごとに ape → ar → aot ×2 → rc を走らせます。device-run は 2026-11-30 の日付で別に走らせます。`GCP_PREVHELP=$W/prevhelp-all`。）

`bin/skills.tsv`（skill / help 日付 / prevhelp 日付）:
```
gcp-agent-platform	2026-11-14	2026-11-26
gcp-agent-platform-ml	2026-11-28	2026-11-28
gcp-agent-search	2026-11-14	2026-12-01
gcp-ai-apis	2026-11-28	2026-11-28
gcp-api-management	2026-11-30	2026-11-30
gcp-apigee	2026-11-30	2026-11-30
gcp-apigee-ops	2026-11-30	2026-11-30
gcp-bigquery	2026-11-14	2026-12-01
gcp-cli	2026-11-14	2026-12-01
gcp-compute	2026-11-14	2026-12-01
gcp-data-pipelines	2026-11-28	2026-11-28
gcp-databases-nosql	2026-11-14	2026-12-01
gcp-databases-relational	2026-11-14	2026-12-01
gcp-devops	2026-11-14	2026-12-01
gcp-dialogflow	2026-11-28	2026-11-28
gcp-foundation	2026-11-14	2026-12-01
gcp-gemini-enterprise-cx	2026-11-14	2026-12-01
gcp-gke	2026-11-14	2026-12-01
gcp-hybrid-migration	2026-11-30	2026-11-30
gcp-iac	2026-11-14	2026-12-01
gcp-integration	2026-11-14	2026-12-01
gcp-knowledge-catalog	2026-11-14	2026-12-01
gcp-media-apis	2026-11-28	2026-11-28
gcp-messaging-workflows	2026-11-14	2026-12-01
gcp-networking	2026-11-14	2026-12-01
gcp-observability	2026-11-14	2026-12-01
gcp-run	2026-11-14	2026-12-01
gcp-sdp-fraud-defense	2026-11-28	2026-11-28
gcp-security	2026-11-14	2026-12-01
gcp-security-compliance	2026-11-14	2026-12-01
gcp-storage	2026-11-14	2026-12-01
gcp-vmware-engine	2026-11-30	2026-11-30
```

`bin/gen_all.sh`:
```bash
#!/bin/bash
set -uo pipefail
R=<REPO_ROOT>; G=$R/_/tools/gcp
W=<SCRATCH>/gcp-left/regen
OUT="$1"; GM="${2:-$G/gen_machine.py}"; LG="$OUT.log"
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 1; }
mkdir -p "$OUT" "$LG"; cd "$R" || exit 1
while IFS=$'\t' read -r SK HD PD; do
  GCP_HELP_DATE=$HD GCP_PREVHELP_DATE=$PD HELP=$W/help python3 -I "$GM" "$SK" "$OUT" > "$LG/$SK.gen.log" 2>&1 || { echo "$SK gen failed rc=$?"; tail -3 "$LG/$SK.gen.log"; }
done < $W/bin/skills.tsv
GCP_HELP_DATE=2026-11-30 HELP=$W/help python3 -I "$GM" gcp-devops "$OUT/.dr" --only gcloud --groups device-run > "$LG/gcp-devops-dr.gen.log" 2>&1 || echo "dr gen failed"
cp -Rp "$OUT/.dr/gcp-devops/references/gcloud/device-run/." "$OUT/gcp-devops/references/gcloud/device-run/"
echo done
```

`tools/measure.py`: 再生成ツリーと main の gcloud / commands / rest / rest-schemas / iam をファイルごとに difflib.unified_diff(n=3) で比較し、次の値を JSON に出して表を印字します。
- st（A / D / M）
- add / rem（+行 / −行）
- dbytes（差分バイト）
- fbytes / flines（再生成後のファイルのバイト数 / 行数）

`tools/pack_diff.py`: measure の JSON から PR 本数を数えます。
- 重さは max((add+rem)/4500, dbytes/340000) です。
- 単位は pr_plan.py と同じです（iam とカテゴリ直下のファイルは 1 単位、他は `<cat>/<name>/`、カテゴリ直下の README は最後）。
- 1 を超える単位はファイル単位で分けます。それ以外は 1 を超えるまで詰めて数えます。

全文は W の同名ファイルにあります。scratchpad が消えるとなくなるので、必要なら main 側で保存してください。