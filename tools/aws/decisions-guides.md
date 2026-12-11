# AWS 波 1 手書きガイドのユーザー決定（2026-12-02）

brief-guides.md の報告に対するユーザー決定と、その反映先。v1（`out/guides-units-v1/`）は変えずに残し、v2 を
`out/guides-units-v2/` に作った。

## 決定

1. **コードの無いページ**: 20 行以下でコードの無いページ（v1 の報告で 463 件）はページにしない。残るコードの無いページは
   通常の借用規則（同じスキルの範囲内の関連ページから verbatim の fence を借り、`Snippet taken from <URL>`）。関連ページが
   無いもの（v1 の no-donor 31 件）は統合する。AWS のガイドに fence の例外は設けない。
2. **CLI**: `wait` の 510 ページは botocore の waiter 定義から機械生成（`tools/gen_cli_waiters.py`、出力 `out/cli-waiters/`）。
   `Generated example (not in the official docs)` の行は AGENTS.md の機械生成ページの例外に当てはまる場合だけ使い、
   そうでなければ help 自身の例を使う。残る約 130 の CLI 固有・モデルの無いコマンドは手書きの unit にする。
3. **CDK**: L2 クラスのある 98 モジュールの README を転記する（1,500 行を超える 14 件は分割）。Apache-2.0 のライセンス章を
   足す。L1 は存在しない CFN のページへ案内せず、Cfn* と CloudFormation の型の対応を本文 / Notes に書く。
4. **言語タブ**: JavaScript / TypeScript、Python、Rust、AWS CLI（シェル）のタブだけを残し、.NET / C#、Java、Go、Kotlin、
   PHP、Ruby、Swift、C++ 等は外す。外した言語はページごとに Notes に 1 回書く。テンプレートと `guide_check_unit.py` を更新する。
5. **ライセンス**: boto3 の rst と CDK の README の Apache-2.0 の章を `make_license_draft.py` に足し、aws-sdk-python の
   unit の blocked を解除する。

## 反映と、決定の適用で判断した点

- 決定 1 の 463 件: 本文を確かめると、リンク一覧（リンクだけの箇条書きが本文の過半、または本文なし）は 96 件だけで、
  残る 367 件は短い手順・説明（例: IAM `gs-identities-mfa`、Identity Center `emergency-access-return-to-normal-operations`）
  だった。リンク一覧の 96 件はページにしない（status `toc-merged`。カテゴリ README の索引が代わりになる）。本文のある
  367 件は消さずに「merge」側を適用し、同じカテゴリの関連ページへ `###` の節として統合する（flag `merge-short`、借用は
  不要、統合先の Notes に 2 本目の `- Source:`）。v1 報告の「多くはリンク一覧」は誤りだった。
- 決定 1 の no-donor: 借用元の探索をカテゴリ → 同じガイドの TOC 第 1 階層 → 同じガイドに広げ、カテゴリ内に借用元の無い
  17 ページ（決定時の 31 件から、toc-merged・言語の除外で減った残り）は flag `merge` で統合する。
- 決定 2: 生成ページの fence は CLI reference の Synopsis と Examples（公式の help の verbatim）で足りるため、
  `Generated example` の行は使っていない（AGENTS.md の例外は `references/api/` と `references/iam-actions/` の要求行だけで、
  CLI のコマンド行は当てはまらない）。本文の出典は CLI v2 command reference の twin（CC BY-SA 4.0 / MIT-0、LICENSE.md の
  1・2 章）。botocore 1.44.15 の waiters-2.json（Apache-2.0）は照合だけに使い、値はページに載せていない（ライセンス章の
  追加が不要）。担当は aws-cli（計画: CLI 固有コマンドは aws-cli）。assign.tsv で OUT のサービスの 15 名前空間・130 ページは
  作らない。CLI 固有の手書きページも OUT を除く 129 ページ（カテゴリ `cli-high-level-commands` / `cli-service-customizations`）。
- 決定 3: README の出典は npm `aws-cdk-lib` 2.278.0 の jsii アセンブリ（tarball SHA-256
  `a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec`）。`source:` は
  `https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.<module>-readme.html`（2 件を GET して title を確認。存在しない
  モジュールは title が "404"）。L1 の対応は `data/guides/cdk/cdk-l1-map-2.278.0.tsv`（1,981 クラス、型の取れない 18 件は空欄）。
- 決定 4: "Windows PowerShell" / "Windows Command Prompt" のタブは AWS CLI を動かすシェルとして残し、タブ名 "PowerShell"
  （AWS Tools for PowerShell）は外す。v1 で option（language-out）だった言語別ページ 112 件は exclude にした。
- 決定 5: 共通の `LICENSE.draft.md`（1〜5 章）は変えない（main と機械生成 unit の LICENSE.md が一致したままになるように）。
  6 章を足したスキル別の草案 `LICENSE.draft.aws-sdk-python.md`（boto3 1.44.15、NOTICE verbatim）と
  `LICENSE.draft.aws-cdk.md`（aws-cdk-lib 2.278.0、NOTICE 499 行 verbatim）を `make_license_draft.py --extra` で作り、
  `guide_check_unit.py` はスキル別の草案があればそれと照合する。aws-cdk の LICENSE.md は約 840 行になる。

## ファイル

- `tools/guide_scope_v2.py` → `data/guides/v2/_rows.tsv`（v2 の全行）
- `tools/guide_units.py --rows`（v2）→ `out/guides-units-v2/`
- `tools/gen_cli_waiters.py` → `out/cli-waiters/`
- `tools/make_license_draft.py --extra` → `LICENSE.draft.aws-sdk-python.md`、`LICENSE.draft.aws-cdk.md`
- `out/guides-units-v2/ISSUE_TEMPLATE.md`（template v2）、`tools/guide_check_unit.py`（言語・スキル別草案・v2 の行）

## 決定（2 回目、2026-12-02）と v3 への反映

v2（`out/guides-units-v2/`）は変えずに残し、v3 を `out/guides-units-v3/` に作った。

1. **短い本文のページ 367 件**: 関連ページの節として統合する（`merge-short`）。承認。v3 では新たに include にした
   ページにも同じ規則を当て、`merge-short` は 371 件、`toc-merged` は 100 件。
2. **option のページ**（v2 時点 1,399 件）:
   - include: SDKs and Tools Reference Guide（sdkref）→ aws-cli のカテゴリ `sdkref`。CloudFormation TemplateReference の
     リソース以外（intrinsic functions / transforms / helper scripts / resource specification と schemas / 導入）→
     aws-cloudformation のカテゴリ `template-reference`。
   - **TemplateReference は決定 3-3 で除外していた。今回の 44 件はユーザーの明示的な上書きで、リソース以外の部分に
     限る。** 44 件のうちリソース型の索引ページ 2 件（`Alexa_ASK`、`cfn-reference-shared`、TOC では「Resource and
     property reference」の下）はリソース部分として exclude にし、決定 3-3 を維持した。残る 42 件は include 39 と
     toc-merged 3。
   - sdkref 55 件のうち `jvm-system-properties`（AWS SDK for Java / Kotlin 専用の設定ページ）は決定 4（言語だけの
     ページは exclude）により exclude。残る 54 件は include 53 と toc-merged 1。
   - exclude: SDK のコード例ページ 883、Identity Center のアプリ別カタログ 328、boto3 の波 1 以外の例 27、Cloud9 1。
   - deferred（後の波で再検討。status `deferred`）: CDK Blocks 27、cfn-guard 22、S3 Encryption Client 12。
3. **全体の量**: 受け入れ。

### 反映の結果（コマンドの出力から）

- 行の状態: include 3,676、exclude 2,231、toc-merged 100、deferred 61（option 0）。
- 手書き: 202 unit、出力 3,721 ページ、見積もり 608,305 行（v2: 197 unit、3,627 ページ、594,506 行）。blocked の unit は 0。
- 変わったのは aws-cli（11 → 14 unit）と aws-cloudformation（21 → 23 unit）だけで、他のスキルの unit ファイルは v2 と
  バイト一致。カテゴリの順に入るため aws-cli-14 以降と aws-cloudformation-19 以降は番号と中身が v2 から変わった。
- 1 ページの上限（1,500 行 / 100,000 B）を超える `oversized-part` の行は 7 件（v2 の 6 件 + sdkref の
  `service-protocol-updates-2`、1 つの表の節が 118,612 B）。うち 3 件は 1 ページだけで unit の上限も超える
  （aws-iam-24、aws-iam-32、aws-cloudformation-14）。テンプレートは `oversized-part` で停止して報告する指示のため、
  この 7 unit（aws-cli-14、aws-cli-18、aws-cloudformation-14、aws-cloudformation-21、aws-iam-24、aws-iam-32、
  aws-iam-35）は扱いが決まるまで起票を保留する候補。
- パイロット（aws-iam-49、v2 と v3 でバイト一致）を v3 の unit で再検査: 指摘は main 側の既存 1 件のみ。

### ファイル（v3）

- `tools/guide_scope_v3.py` → `data/guides/v3/_rows.tsv`、見出しの索引 `data/guides/v3/sections/`
- `tools/guide_units.py --rows data/guides/v3/_rows.tsv`（ratio 1.0、`--overhead 12,1300`）→ `out/guides-units-v3/`
- `out/guides-units-v3/ISSUE_TEMPLATE.md`（template v3: sdkref と TemplateReference のページ規則）
- `tools/guide_check_unit.py`: `out/guides-units-v<N>/` の unit は `data/guides/v<N>/_rows.tsv` で照合する

## 決定（3 回目、2026-12-02）と v4 への反映

- v3 での 2 つの判断（TemplateReference のリソース型索引 2 件の除外、`jvm-system-properties` の除外）は承認。
- `oversized-part` の 7 unit は選択肢 (a): 大きな表を行で分ける。v3 は変えずに残し、v4 を `out/guides-units-v4/` に
  作った（行の索引は v3 の `data/guides/v3/_rows.tsv` をそのまま使う）。

### 反映の方法

- `tools/guide_units.py` の `split_rows`: 見出しで分けた部分がまだページの上限を超えるときだけ、表のデータ行の前と
  CLI リファレンスの Options の項目（`` `--name` (type) `` の行）の前を分割点に足して分け直す。表の途中から始まる部分は
  表の見出し行と区切り行を先頭に繰り返す（flag `repeat-header=a-b`、入力の行番号）。こうして分けたページは
  すべての部分を `<page>-part-<n>.md` にし、flag `row-split` と `part=n/m` を付ける。sections_index の無い CLI
  リファレンスのページは、入力の見出しから分割点を取る。
- 各部分の Notes の先頭に `- Part n of m of <URL>`、`## Related` に他の部分へのリンク。部分が複数の unit に分かれる
  ときは、リンク切れを出さないため、後の unit が自分の部分から先の部分へリンクし、先の部分の Related にも自分の部分への
  リンクを足す。
- 検査: `tools/verify_row_split.py`（新規、読み取り専用）が全 unit・全行の上限と、各ページの部分の input_range が
  連続し、繰り返した見出し行を除いて連結した行が入力とバイト一致し、表の行が入力の表の行と同じ順で一致することを確かめる。
  `tools/guide_check_unit.py` は書いたページについて Part の行、Related のリンク（先の unit の部分からの逆リンクを含む）、
  ページの表の行 = 繰り返す見出し行 + input_range の表の行を確かめる。
- ISSUE_TEMPLATE v4: `oversized-part` で停止する指示を外し、row-split の部分の書き方を足した。

### 結果（コマンドの出力から）

- 7 ページすべてを分けた: service-protocol-updates 2 部分（表 2 つ・42 行）、emr-create-cluster 3 部分（表なし、
  Options の項目で分割）、supported-resources 3 部分（1,302 行）、resource-import-supported-resources 8 部分（1,416 行）、
  IAM の last-accessed の 2 ページ各 5 部分（各 397 行）、reference_aws-services-that-work-with-iam 4 部分（435 行）。
  `verify_row_split.py`: 7 ページとも連結がバイト一致・表の行が一致、上限超えの unit・行 0、findings 0。
- 手書き 201 unit、出力 3,738 ページ、見積もり 608,567 行。最大の unit は 4,347 行 / 327,675 B。blocked 0。
  aws-iam は 48 → 46 unit、aws-cloudformation は 23 → 24 unit（上限超えの 1 ページ unit が無くなり詰め直したため）。
  aws-iam-23 以降、aws-cloudformation-14 以降、aws-cli-14・18・19 は v3 と番号・中身が違う。パイロットの unit は v4 では
  aws-iam-47（v3 の aws-iam-49 とバイト一致）。
- 書いたページの検査を合成ページで確認: 正しい部分は指摘 0、表の行を 1 行落とすと NG、先の unit の部分の Related に
  逆リンクが無いと NG。

### ファイル（v4）

- `tools/guide_units.py`（row-split）、`tools/verify_row_split.py`（新規）、`tools/guide_check_unit.py`（row-split の検査）
- `out/guides-units-v4/`（`ISSUE_TEMPLATE.md` template v4）

## cli-waiters の unit の詰め直し（2026-12-02）

- v1（`out/cli-waiters/_units.tsv`）は cli-waiters-1 に LICENSE.md（325 行）と SKILL.md が加わると上限を超えた。
  `tools/cli_waiter_units_v2.py`（新規）で、unit_tree.py build が書くファイルを実ファイルから数えて詰め直し、
  `out/cli-waiters/units-v2/_units.tsv`（列は v1 と同じ）に書いた。数えるもの: ページ、README（最初の unit は見出し
  4 行 + 行、以後は行だけ）、LICENSE.md（最初の unit だけ、325 行 / 18,530 B）、SKILL.md の見込み 150 行 / 12,000 B。
  上限 4,350 行 / 328,000 B。
- 結果: 8 unit のまま（最大 4,332 行、cli-waiters-1 は 4,294 行 / 176,007 B）。aws-cli の手書き unit の番号
  （aws-cli-9 から）は変わらないため、guides-units-v4 をそのまま使う（v5 は作らない）。
- `unit_tree.py` は `out/cli-waiters/_units.tsv` を読むので、v2 の一覧を使うには読む先の変更が要る（unit_tree.py は
  別のエージェントの管理で、ここでは編集していない）。
