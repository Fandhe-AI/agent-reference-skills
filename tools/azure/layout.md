# Azure スキルのファイル配置（layout v1.8、2026-12-02）

機械生成（`tools/gen_*`、本ファイルの所有者）と手書きガイド（`tools/guide_*`、並行エージェント）が共通で従う配置と書式。
変更するときは版を上げ、末尾の変更履歴に書く。パスは `skills/<skill>/` からの相対。

## 1. スキルの中身

```text
skills/azure-<x>/
  SKILL.md                         ← frontmatter 3 キー（name / description / user-invocable）+ 本文。部分版は §6
  LICENSE.md                       ← §7（全 Azure スキルに必須。tools/make_license.py が生成）
  references/
    <guide-category>/README.md     ← 手書きガイド（guide_* の担当）。H1 + `| Name | Description | Path |` のみ
    <guide-category>/<page>.md
    rest/README.md                 ← REST unit の索引（機械生成）
    rest/<unit-slug>/README.md     ← unit 内ページの索引
    rest/<unit-slug>/operations-N.md
    rest/<unit-slug>/types-N.md
    cli/README.md                  ← az のトップレベルグループの索引（機械生成）
    cli/<group>/README.md
    cli/<group>/<page>.md          ← §3.2
    rbac/README.md                 ← provider 操作ページとロールページの索引（機械生成）
    rbac/<provider-slug>.md        ← provider の operation 表（大きければ <provider-slug>-N.md）
    rbac/roles-N.md                ← スキルに割り当てた組み込みロール（権限表 + ロール定義 JSON）
    azurerm/README.md, azurerm/<kind>/README.md, azurerm/<kind>/<name>.md   ← azure-terraform のみ（§3.6）
  samples/ scripts/                ← 手書き側（任意）
skills/azure-services-index/
  SKILL.md, LICENSE.md
  references/docs-index/README.md        ← tier 2 サービスの公式 docs の目次（URL と見出しのみ、§3.5。各ページに担当スキル）
  references/docs-index/<service-slug>.md
  references/<hub-category>/README.md
  references/<hub-category>/<service-slug>.md   ← サービス 1 ページ（§3.4）
```

- 予約カテゴリ名: `rest` / `cli` / `rbac` / `docs-index` / `azurerm` は機械生成専用。手書きガイドのカテゴリはこれ以外の名前にする（≤ 22 カテゴリ/スキル）。
- `<unit-slug>`: spec の `spec_path`（例 `network/resource-manager/Microsoft.Network/Network`）から作る。
  plane の区切り（`resource-manager` / `data-plane`）を除いた各セグメントを小文字化し `.` `_` を `-` に置き換え、
  先頭のサービスディレクトリと重複する語を省いて `-` で連結、data-plane は末尾に `-data-plane`。
  全 588 unit で一意であることを gen_rest.py が検査し、対応表を `out/gen7/rest_units.tsv`（spec_path → skill → slug）に出す。
- `<group>`: az のトップレベルグループ名（`az storage` → `storage`）。`<provider-slug>`: RBAC provider 名の小文字化（`.` → `-`）。
- `<service-slug>`: サービス名の小文字化・英数字以外を `-` にしたもの（索引スキルのみ）。

## 2. ページ共通の書式

- frontmatter は `source:` 1 キーのみ（ピン留めした GitHub blob URL。§4）。
- H1 → `## Signature / Usage` → `## Options / Props` → `## Notes` → `## Related` の順（H2 はこの 4 つのみ、空なら省略可。
  `## Notes` と `## Related` は必須）。項目は `### ` 見出し。
- 本文は英語。原典の説明文は 1 行に畳んで verbatim（短縮・言い換えなし）。`|` は `\|`、コードスパン外の `<` `>` は `\<` `\>` に
  エスケープし（`<placeholder>` を残す。AWS で HTML 変換時に消えた反省）、閉じないバッククォートは最後の 1 個を `` \` `` にする。
- `## Notes` の先頭に `- Source: <URL> (<識別子>, retrieved 2026-12-02)` を必ず置く（識別子 = commit SHA / タグ / api-version）。
  生成ページは続けて `- Generated from <原典> by a script; ...` の 1 行で生成物であることを書く。
- `## Related` は同じスキル内の相対リンクのみ（README と隣接ページ）。他スキルは平文のスキル名。スキルルート外へのリンク禁止。
- README（カテゴリ索引）は H1 + 空行 + `| Name | Description | Path |` の表のみ（前置き文・距離線なし）。Path 列はリンク `[x.md](./x.md)`（reference-template.md）。
- fenced code block の規則は §5（機械生成は AWS と同じ例外、コード例の無いページは理由の行）。

## 3. 機械生成ページの中身

### 3.1 REST（`references/rest/<unit-slug>/`）

- 対象版（phase0-B 2.1 の readme 規則）: stable tag の全 operation + それより新しい preview tag にだけある operation（`preview-only`）
  + stable-in-preview-tag。operation ごとに api-version を書く。x-ms-examples の JSON は載せない（ユーザー決定 b）。
- `operations-N.md`: `### \`<operationId>\`` ごとに、要求行（`METHOD path`）、api-version、preview の別、summary / description、
  long-running（`x-ms-long-running-operation` と final-state-via）、pageable（`x-ms-pageable` の nextLinkName / itemName）、
  その他の `x-ms-*` フラグ、パラメーター表（`| Name | In | Type | Required | Constraints | Description |`。$ref は解決し、
  common-types の共通パラメーターは名前・型・説明まで展開）、Responses 表（`| Status | Type | Description |`、`default` を含む）。
  型は `types-N.md#<anchor>` へのリンク。operationId の見出しはそのまま（照合キー）。
- `types-N.md`: 定義ごとに `### \`<TypeName>\``、説明、`allOf` の親、discriminator、プロパティ表
  （`| Name | Type | Required | Read-only | Constraints | Description |`）、enum の値表（`x-ms-enum` の name / modelAsString / 値の説明）。
  unit の operation から到達する型だけを載せる（到達しない定義は載せない）。common-types の型は `common-types/...` の名前で 1 回だけ展開。
- 1 operation / 1 型が単独で上限を超える場合だけ、その 1 件で 1 ページにする（あれば report に列挙）。

### 3.2 az CLI（`references/cli/<group>/`）

- 出典は `MicrosoftDocs/azure-docs-cli` の `docs-ref-autogen/Latest-version/latest/**.yml`（コア 2.94.0 + 拡張）。
- ページはサブグループ単位: `az <group> <sub> ...` → `<sub>.md`、`az <group> <cmd>`（直下のコマンド）→ `<group>.md`。
  上限を超えるサブグループは 3 語目で分け（`<sub>-<sub2>.md`）、それでも超えれば `-N` で連番分割。
- コア版と拡張版が同名で両方ある 388 コマンドは `### az <command>` を 1 回だけ置き、その下に `#### Core (Azure CLI 2.94.0)` と
  `#### Extension \`<name>\``を並べる（両方にある旨はグループの importantNote を verbatim で Signature / Usage に載せる。原典に無い「置き換える」等の説明は書かない）。
- コマンドごとに `### az <command>`（照合キー）、summary、状態（GA / Preview / Experimental / Deprecated と
  previewOrExperimentalInfo・非推奨メッセージ verbatim）、コア / 拡張（拡張名と必要な az の最低版）、description、
  構文（`text` フェンス、YAML の syntax verbatim）、パラメーター表（`| Name | Required | Default | Accepted values | Group | Description |`、
  別名を含む）。グローバル引数（`--debug` 等）はページごとに `## Signature / Usage` の表に 1 回だけ（README は索引表のみのため）。
  ページの `## Signature / Usage` には、そのページのコマンドの親グループと上位グループの summary / status / description / 非推奨・preview の文も載せる。
  例は YAML の examples を verbatim（`azurecli` フェンス、summary を前置）。
- 破壊的・権限の広い例（decisions.md 2026-12-02）: 例は verbatim のまま変えない。ページの例に次のどれかがあれば、`## Notes` に
  `- Caution: some examples on this page are destructive or grant broad access and are kept as published: <種類>: <コマンド>, ...; ...`
  の 1 行を自動で出す（gen_az.py の RISK）: `--yes` / `-y`（確認を省く）、`az group delete`、`--public-access blob|container` /
  `--allow-blob-public-access true`（公開 blob）、`az role assignment create` に `Owner` / `Contributor`。

### 3.3 RBAC（`references/rbac/`）

- `rbac/<provider-slug>.md`: provider の operation 表（`| Operation | Description |` を Action / DataAction の節に分けて verbatim）。
  出典 `MicrosoftDocs/azure-docs` `articles/role-based-access-control/permissions/<category>.md`。原典にコードが無いので fence は無く、
  `## Notes` に `- No official example: ...` の行を置く。
- `rbac/roles-N.md`: スキルに割り当てたロール（`data/assign_rbac_roles.tsv`）を名前順に、`### <Role name>` ごとに説明、ID、
  権限表（Actions / NotActions / DataActions / NotDataActions と説明）、ロール定義 JSON（`json` フェンス、ページの JSON を verbatim）。
  出典 `built-in-roles/<category>.md`。
- 担当の無いロール（`assign_rbac_roles.tsv` で ORPHAN だけ、または OUT だけ: `Reader`・`App Compliance Automation Reader`）は
  `azure-rbac-identity`（decisions.md 2026-12-02）。gen_rbac.py と check_coverage.py が同じ規則で扱う。

### 3.4 索引スキル（`azure-services-index`）

- 1 サービス 1 ページ: 状態（GA / preview / retiring（日付・公式文・移行先）/ retired = 対象外）、担当スキル（または「対象外」）、
  REST unit、az グループ、SDK パッケージ（JS / Python / Rust）、RBAC provider、旧名、docs URL。退役告知のある 13 件はここだけに載る。
- provider の対応: RBAC の operations 記事の `Azure service` 行・Learn「Resource providers for Azure services」の表（`data/rp_map.tsv`）・
  サービスの toc.json にある `/azure/templates/microsoft.*` リンク。az グループ: toc.json の `/cli/azure/<group>` リンク（と担当スキルの
  グループ）。対応しないサービスは `none matched` と書き、一覧を `out/gen7/index_unmapped.tsv` に出す。
- `/azure/developer` の担当は azure-sdk-js / azure-sdk-python / azure-sdk-rust / azure-developer-tools（decisions.md。gen_index.py の
  OWNER_OVERRIDE）。公式の例は無いので fence は無く、`- No official example:` の行を置く。現行の Learn ページが無い（退役・リンク切れ）
  サービスは識別子を書けないので、gen_index.py が `out/gen7/check_allow_generated.tsv`（kind=ident、理由付き）に出す。

### 3.5 tier 2 の docs 索引（`azure-services-index/references/docs-index/`）

- 公開ミラーの無い（tier 2 / 不明）サービスのうち、担当スキルがあり退役・リンク切れでないもの。`data/toc/` の toc.json から、
  目次の見出し（`toc_title` の階層）と en-us の URL の表だけを作る（ページ本文は取得も転記もしない）。`source:` はサービスの docs URL、
  `## Notes` に `- Not transcribed:` と `- No official example:` の行。置き場所は azure-services-index（decisions.md 2026-12-02
  「gen3 の結果を受けて」。AGENTS.md の azure-* の例外で fence を省けるのは rbac・azure-services-index・Learn のガイドだけ）。
  1 サービス 1 ページ（大きければ -N）で、`## Signature / Usage` に担当スキル（REST・az・ロールの機械生成ページの所在）を書く。

### 3.6 Terraform AzureRM provider の docs（`azure-terraform/references/azurerm/`）

- hashicorp/terraform-provider-azurerm のタグ `v5.15.0`（`78bd7e69`）の `website/docs/**` 1,672 ファイルを 1 ファイル 1 ページで転記
  （`r` → `resources`、`d` → `data-sources`、トップの 2 ファイル → `provider/`、他は同名のディレクトリ）。例は verbatim。
- 変更は次だけで、各ページの `## Notes` の `- Changes:` 行に書く: YAML frontmatter を外す、H1 以外の見出しを 1 段下げて
  `## Signature / Usage` の下に入れる、写したページを指すリンクはパスの並びで前のページなら相対リンク・後ろなら文字（`label (see `azurerm/<kind>/<name>.md`)`。
  互いに指し合うページが 1 PR を超える強連結成分になるのを避ける）、それ以外のサイト相対リンクと空のリンクは文字にする、
  行頭のハードタブをスペースに。加えて Markdown の書式だけを markdownlint に合わせて正規化する（文言とコードブロックは変えない）:
  リストの記号 `*` を `-` に、入れ子のリストの字下げを 2 の倍数に、記号の後の余分な空白・空白だけの行・連続する空行を詰める、
  水平線を `---` にし、本文の直後の `---` の前に空行を入れる（setext 見出しにしない）、前後が空白の単独の `*` を `\*` に。
  H1 は本文の位置にかかわらず（先頭が HTML コメント等でも）ページのタイトルにする。種類と件数は Changes 行に出る。
  `- License: MPL-2.0 ...` の行で LICENSE.md（MPL-2.0 全文）へリンクする。

## 4. `source:` と `- Source:` の形

| 種別 | `source:` | Notes の `- Source:` に入れる識別子 |
| --- | --- | --- |
| REST | `https://github.com/Azure/azure-rest-api-specs/blob/<SHA>/specification/<spec_path>/readme.md` | commit SHA、readme の tag、api-version |
| az | `https://github.com/MicrosoftDocs/azure-docs-cli/blob/<SHA>/docs-ref-autogen/Latest-version/latest/<path>.yml` | commit SHA、Azure CLI 2.94.0（拡張は拡張名） |
| RBAC | `https://github.com/MicrosoftDocs/azure-docs/blob/<SHA>/articles/role-based-access-control/<file>.md` | commit SHA |
| 索引 | 公式 docs の en-us URL（`https://learn.microsoft.com/en-us/...`） | git_commit_id（Learn のメタデータ）か取得日 |
| 手書き（tier 1 / 3） | Learn の en-us URL | git_commit_id（非公開リポジトリのものは開けない旨を併記）と取得日 |
| docs-index | サービスの docs の en-us URL | 入口ページの git_commit_id と取得日 |
| azurerm | `https://github.com/hashicorp/terraform-provider-azurerm/blob/v5.15.0/website/docs/<path>` | タグ v5.15.0 と commit SHA |

SHA の pin: REST `c3502379990ac2bf75ebc51f71327a817efa3f39`、az docs `e3f9c4ae51ac3f475479deb861b387b115ef43ae`、
RBAC docs `4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0`、azurerm `78bd7e69c273b4017d85e135a61445218ea1935c`（`out/gen7/PINS.md`）。

## 5. fenced code block（decisions.md 2026-12-02 で確定）

| ページ | fence | check_skills.py の判定 |
| --- | --- | --- |
| REST `operations-N` | 要求行の例外（AWS の aws-* と同じ）: ``Generated example (not in the official docs): the request line of `<operationId>`, built from the OpenAPI path, method and `api-version` of the spec; no values or body.`` の行 + 空行 + `http` の fence に `METHOD path[?api-version=<info.version>] HTTP/1.1` の 1 行だけ。api-version は query の api-version パラメーターを持つ operation だけ | 必須。`--specs` `--rest-ops` で spec から作り直して 1 バイト単位で照合（生成器は使わない） |
| REST `types-N` | ページの型の 1 つを OpenAPI ファイルから行番号付きで verbatim に抜く（``Snippet taken from <blob>#La-Lb (definition `X`, lines a-b of the OpenAPI file, verbatim):``。AWS の shapes ページと同型） | 必須。pin した spec の該当行と照合 |
| az | 各コマンドの syntax（`text`）と help の examples（`azurecli`）を verbatim | 必須。`--az-commands` で、例を持つコマンドの節に `azurecli` が 1 つ以上 |
| RBAC roles-N | ロール定義 JSON（verbatim） | 公式の例があるので載る |
| RBAC provider / 索引（docs-index を含む azure-services-index） | 原典にコードが無い → fence なし、`## Notes` に `- No official example: <理由>` | fence も理由の行も無ければ NG |
| azurerm | 原典の例を verbatim。原本に例の無いページ（`d/nat_gateway` の 1 件）は同じスキルの関連ページ（`r/nat_gateway`）の例を `Snippet taken from <URL>` 付きで verbatim に借りる（gen_azurerm.py の BORROW。借りる先が無ければ生成を止め、関連ページへの統合を決める） | fence 必須（AGENTS.md の例外の範囲外） |
| 手書きガイド | gcp-architecture と同じ例外: 公式ページ自身にコードがある場合だけ載せる。無ければ理由の行 | 同上 |

借用（無関係なページの例）はしない。gen1 / gen2 の readme `input-file` 抜粋と `az provider operation show` の借用はやめた。

fence を省けるのは AGENTS.md の範囲（rbac・azure-services-index・Learn のガイド）だけで、範囲外の個別許可（`--allow` の kind）は設けない
（decisions.md 2026-12-02）。

## 6. SKILL.md と分割投入

- 1 スキルの PR 列 = 手書きガイドの unit（先）→ 機械生成の unit（後）。tier 2 のスキルは機械生成のみ。
- unit のファイル名: 手書き `out/guides-units-v<N>/<skill>-<n>.tsv`（guide 側。2026-12-02 時点の現行は `out/guides-units-v8/`。同じディレクトリの `_units.tsv`・`_summary.tsv`・`_page_tiers.tsv`・`_skipped.tsv` は unit ではない。版は guide 側が上げ、現行は phase1-guides.md を見る）、機械生成 `out/units-v7/<skill>-m<n>.txt`（gen 側）。
- 秘密情報らしい値の確認待ち: azurerm の例の 72 種（`data/secret_held.tsv`、sha256 のみ。利用者が `out/gen3-secret-review.tsv` で確認中）は
  許可リスト（`data/secret_allow.tsv`、確認済みの 18 件）に入れない。mark_held_units.py が、その値を含むページのある unit に
  `held_for_secret_review=yes` を付けた `out/units-v7.plan.tsv` と一覧 `out/units-v7.held.txt` を出す。これらの unit は確認が済むまで起票しない。
  secret_gate.py の要確認ヒットはすべて保留の unit に入っていることを同じスクリプトで確かめる（外にあれば終了コード 1）。
  保留の unit のページへ相対リンクする unit（推移的）も `blocked_by_held=yes` とし `out/units-v7.held.blocked.txt` に出す（保留の後に起票）。
  後から起票する unit の部分版 README / SKILL.md は、unit の番号ではなくその時点の main にあるページから作る。
- LICENSE.md は全 41 スキル分を `out/gen7/<skill>/LICENSE.md` に生成する（make_license.py。機械生成ページの無い SDK 3 スキルは `out/gen7/_license-only/<skill>/LICENSE.md`）。
  スキルの最初の PR（ガイドがあればガイドの unit 1、無ければ m1）がこれを含める。plan_units.py は保守的に m1 に数えている。
- 各 PR は部分版 SKILL.md（予約 150 行 / 12,000 B）を含み、その時点でスキルにあるカテゴリだけを対応表に載せる。
  description は既存キーワードを削らず累積する。最後の PR で完全版にする。
- SKILL.md の見出しは手書き側と共通: ディレクトリ構成 → 探索手順 → タスク → カテゴリ → README → 対象外 → 他スキルとの使い分け → 出典とライセンス。
  「他スキルとの使い分け」の機械生成の行は割り当て表（assign_kind.tsv の共有）と decisions.md の決定だけから作り（make_license.py の boundaries()）、手書き側は自分のページ由来の行を同じ見出しの下に足す。
- 機械生成の SKILL.md 部品は `out/gen7/<skill>/SKILL.md`（frontmatter・ツリー・探索手順・`rest` / `cli` / `rbac` の対応表・出典節）。
  手書き側は同じ書式で自分のカテゴリの行を足す。

## 7. LICENSE.md と出典節

- `LICENSE.md`: (1) Microsoft Learn / MicrosoftDocs の文書 CC BY 4.0（帰属・変更の記載。変更の記載は、ガイドは抜粋・再構成、
  Learn のマークアップ（moniker / zone / タブ / include / 画像・動画）の除去、C# / Java / Go のコードを外したこと、Adapted 行。リンクの変換は
  機械生成ページだけ）、(2) コード・spec・az リファレンスのコード・SDK の MIT
  （全文）、(3) azurerm docs を含むスキルだけ MPL-2.0（全文と該当ページの一覧）、(4) tier 3（entra-docs）を含むスキルは CC BY 4.0 + MIT の両方を表示。
- SKILL.md の末尾に `## License and attribution` ではなく本文の 1 節「出典とライセンス」（日本語）を置き、`LICENSE.md` へリンクする。

## 8. 上限

- PR: 4,350 行 / 328,000 B（4,500 / 340,000 から部分版 SKILL.md の予約を引いた値）。
- ページ: 1,500 行 / 100,000 B（両方）。どの 1 ページも PR 上限を超えない。超える単独項目は gen の report に列挙する。

## 9. 未決

- なし（tier 2 の docs 索引は §3.5 で確定）。

## 10. 共有の検査ツールの変更（guide 側も同じものを使う）

- `tools/check_skills.py`: `--allow data/check_allow.tsv`（列 path / kind（ja・locale）/ reason。原典の文をそのまま写した結果の
  日本語・en-us 以外の locale の URL をページ単位で許す）を追加。`--require-license` 時に、azurerm docs を出典にするページがあれば
  LICENSE.md に MPL-2.0 の全文（"Mozilla Public License Version 2.0"）、tier 3（entra-docs）を出典にするページがあれば
  "Microsoft Entra documentation" の節を要求する。
- `tools/check_coverage.py`: REST の照合は `source:` の spec_path を完全一致で取る（前方一致だと入れ子の unit を親に数えていた）。
- `tools/check_skills.py`（v1.4）: fence の規則を §5 のとおりにした。**手書きガイドのページも、コードが無ければ `## Notes` に
  `- No official example: <理由>` の行が要る**（無ければ NG）。`--allow` の kind に `ident`（識別子を持たない出典）を追加。
  さらに fence の無いページは AGENTS.md の範囲（rbac / azure-services-index / Learn のガイド）の中でなければ NG（`--allow` では外せない）。
  新しい任意引数 `--specs SPEC_ROOT --rest-ops data/rest_ops.tsv --az-commands data/az_commands.tsv`（機械生成ページの照合用）。
- 現行の生成物は `out/gen7` / `out/units-v7`（gen1〜gen6 は置き換え済み。消していない）。

## 変更履歴

- v1（2026-12-02）: 初版。
- v1.1（2026-12-02）: REST fence の暫定（案 A）、az のコア / 拡張の同名コマンドの書き方、tier 2 の docs 索引を未決として追記。
- v1.2（2026-12-02）: az のグローバル引数とグループ情報の置き場所、unit のファイル名、LICENSE.md の生成と所属 PR を追記。
- v1.3（2026-12-02）: 現行を out/gen2 / units-v2 に変更、共有の検査ツールの変更（§10）、az のコア / 拡張の説明から原典に無い一文を削除。
- v1.4（2026-12-02）: decisions.md の決定を反映。fence の規則（§5）、破壊的な az の例の Notes、担当の無いロール、索引の対応の取り方、tier 2 の docs 索引（§3.5）、azurerm の転記（§3.6）、guide の unit は v6、LICENSE の変更の記載、現行は gen3 / units-v3。
- v1.5（2026-12-02）: decisions.md「gen3 の結果を受けて」を反映。tier 2 の docs 索引を azure-services-index へ移す（§3.5）、範囲外の fence 省略の個別許可をやめ azurerm のコードの無い 1 ページは関連ページの例を借りる（§5）、秘密情報らしい値の確認待ちの unit の印（§6）、azurerm の書式の正規化（§3.6）、現行は gen4 / units-v4。
- v1.6（2026-12-02）: 手書きの unit の版を固定せず書く（§6）、SKILL.md に「他スキルとの使い分け」（§6）、services.tsv の operator-5g-core の docs_path を Phase 0 の取得 URL（`/azure/operator-5g-core`）に直し check_skills.py は `/` だけの docs_path を接頭辞にしない、現行は gen5 / units-v5。
- v1.7（2026-12-02）: Azure Agent Grid の担当を azure-foundry-agents から azure-networking へ（assign.tsv。手書き側と同じ担当。provider・az・SDK の行は元から無い）、手書きの unit は guides-units-v8 が現行と明記、現行は gen6 / units-v6。
- v1.8（2026-12-02）: REST の型の参照の監査。後ろのページの型の文字の指し先を `` `X` (types-N.md#anchor) `` にした（ページ名だけでは同名の型が複数あるページで定義を特定できなかった）。check_skills.py に type_ref_problems（リンク先の見出しと型名の一致・指し先のアンカー・Type 列のリンクの無い型名）を追加、現行は gen7 / units-v7。
