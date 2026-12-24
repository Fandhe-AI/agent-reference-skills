# tools/azure — Azure スキルの生成ツールの保管

保留中の Azure スキル計画（トラッキング issue #2280）の作業ディレクトリ `_/tools/azure/` の 2026-12-11 時点のスナップショット。
`_/` は gitignore 対象のため、ローカルの `_/` が失われても計画を再開できるよう、ツールと小さな判断データだけをリポジトリに置く。
計画の全体像・経緯・再開手順は `docs/azure-skills.md` を参照（別 PR で追加）。

- 中身は作業時のファイルを無加工でコピーしたもの（コード・メモとも編集なし）。例外は保管時のレビューで直した 3 点で、ローカルの作業ツールにも同じ修正を入れた（`tools/run_checks.sh` はどれか 1 つの検査が失敗したら終了コード 1 で終わり、秘密情報ゲートの失敗も含める。`OUT` は `cd` の前に絶対パスにする。`tools/mark_held_units.py` は unit 一覧のファイルが無ければ飛ばさずにエラー終了する）。その後、`tools/mark_held_units.py` は `secret_gate.py` の出力に件数の行が無いか `REVIEW` の行と合わないときも止まり、`tools/secret_feed.py` は対象のページが無ければ失敗で終わり、`tools/secret_gate.py` は差分の見出しと追加行を hunk の行数で分けるようにした（このリポジトリの写しだけ。自己テストは `tools/selftest_fail_closed.py`）。それ以外の指摘はここでは直さない
- 配布スキル（`skills/`）ではなく、`npx skills add` の対象外
- このディレクトリから直接実行する想定ではない。下記の手順で `_/tools/azure/` へ戻してから使う

## 復元手順

リポジトリのルートで、このディレクトリの中身を `_/tools/azure/` へコピーする（`README.md` は不要）。

```bash
mkdir -p _/tools/azure
cp -Rp tools/azure/. _/tools/azure/
rm _/tools/azure/README.md
```

保管したファイルでは作業環境の絶対パスをプレースホルダーに置き換えてある（下記「パスのプレースホルダー」）。コピーした後、`REPO_ROOT` と `SCRATCH` を自分の環境の値にして、次の `python3` で実際のパスに戻す（`sed -i` は macOS と GNU で引数が違うため使わない）。

```bash
REPO_ROOT="$(git rev-parse --show-toplevel)" SCRATCH="/path/to/scratch" python3 -I - <<'PY'
import os, pathlib
rep = {"<REPO_ROOT>": os.environ["REPO_ROOT"], "<SCRATCH>": os.environ["SCRATCH"], "<HOME>": os.path.expanduser("~")}
for p in pathlib.Path(os.environ["REPO_ROOT"], "_/tools/azure").rglob("*"):
    if p.is_file() and p.suffix in {".py", ".sh", ".md"}:
        t = p.read_text(encoding="utf-8")
        n = t
        for k, v in rep.items():
            n = n.replace(k, v)
        if n != t:
            p.write_text(n, encoding="utf-8")
            print("replaced:", p)
PY
```

このアーカイブは分割 PR #2403・#2389・#2404〜#2409・#2415（1/9〜9/9）と、README の追記 1 本で投入した（1/9 はローカルパスを含む履歴を残さないため #2293 を作り直したもの）。なお `data/secret_allow.tsv` は下記の理由で収録していない。

その後、下記「除外したもの」の再取得・再生成を行う。

## パスのプレースホルダー

リポジトリは公開のため、作業環境の絶対パス（作業者のアカウント名を含む）は保管時にプレースホルダーへ置き換えた。置き換えはこの 1 点だけで、ほかの内容は変えていない。

| プレースホルダー | 意味 |
| --- | --- |
| `<REPO_ROOT>` | リポジトリのルート（メモ中の `R`）。`Z` は `<REPO_ROOT>/_/tools/azure` |
| `<SCRATCH>` | セッション用の scratchpad。大きな clone・取得物は `<SCRATCH>/azure`（メモ中の `S`）に置いた |
| `<HOME>` | 作業者のホームディレクトリ（`phase0-B.md` の実行記録の 1 か所のみ） |

プレースホルダーを含むファイル: `tools/gen_all.sh`（`Z` / `S`）、`tools/run_checks.sh`（`Z` / `S`）、`tools/unit_tree.py`（`Z`）、
`tools/selftest_gen_checks.py`（`SPEC_ROOT` = `<SCRATCH>/azure/specs/specification`）、`tools/guide_issue_template.md`、
`out/units-v7/ISSUE_TEMPLATE.md`、`brief-phase0-common.md`、`phase0-A.md`、`phase0-B.md`、`phase0-summary.md`、`phase1-guides.md`。
シェルスクリプトと Python はプレースホルダーのままでは動かないため、上の復元手順で必ず置き換える。

## pin した出典

| 出典 | pin | 用途 |
| --- | --- | --- |
| `Azure/azure-rest-api-specs` | `c3502379990ac2bf75ebc51f71327a817efa3f39`（sparse: `specification/`） | REST ページ（`gen_rest.py`）、`rest_inventory.py` |
| `MicrosoftDocs/azure-docs-cli` | `e3f9c4ae51ac3f475479deb861b387b115ef43ae`（`docs-ref-autogen/Latest-version/latest/`） | az ページ（`gen_az.py`）、`az_inventory.py` |
| `Azure/azure-cli` タグ `azure-cli-2.94.0` | `eb893a4d4bcc98cd156e451234bc7ffe3bf4bd84` | 版の表記、`az_dump.py`（venv の azure-cli） |
| `Azure/azure-cli-extensions` `src/index.json` | `3ae4566e41ea22ae78aad20540161a93b8d111a6`（`gen_all.sh` は `$S/cliext/sha.txt` から読む） | 拡張の版（参考） |
| `MicrosoftDocs/azure-docs`（RBAC） | `4609470fe77f0ccb730b4f23af2aa6fb40fc9ea0`（`articles/role-based-access-control/`） | RBAC ページ（`gen_rbac.py`）、`rbac_inventory.py` |
| `hashicorp/terraform-provider-azurerm` タグ `v5.15.0` | `78bd7e69c273b4017d85e135a61445218ea1935c`（`website/docs`） | `gen_azurerm.py` |
| `Azure/bicep` タグ `v0.49.2` / `Azure/azure-dev` タグ `azure-dev-cli_1.40.0` | `data/tool_versions.tsv` を参照 | 版の表記 |
| `microsoft/azure-skills` / `microsoft/skills` | `data/official_skill_repos_sha.tsv` を参照 | 公式スキル名との衝突確認 |
| `Azure/azure-sdk-for-js` / `azure-sdk-for-python` / `azure-sdk-for-rust` | `d41ccb1ac9c4783983efb1f8931976c7efe0d06b` / `fa4e5c42cc1458b2aaa6652be9b7b222d8f1ba50` / `5923a27c1102c31b24aa20c147415ec8ef3cfca1`（棚卸し時の HEAD。スキルの pin はパッケージ単位の最新 stable タグで、`data/sdk_packages.tsv` の `latest_stable_tag` 列） | `sdk_inventory.py`、`phase0-B.md` |
| Microsoft Learn（en-us のみ） | 取得日 2026-12-02 | `toc.json`・ガイド本文 |

pin の一覧は `tools/gen_all.sh` の `test "$(git -C ... rev-parse HEAD)" = ...` 行と `layout.md` にもある。

## 除外したもの

| 対象 | 除外理由 | 再取得・再生成 |
| --- | --- | --- |
| `data/specs-pinned/`（約 3.0 GB） | 上記 pin の azure-rest-api-specs の sparse checkout のコピー | 上記 SHA で sparse checkout（`specification/` のみ）し直す |
| `data/guides/`（約 830 MB） | Learn から取得したガイド本文とその整形結果 | `guide_inventory.py <Z/data> <out_dir>` → `guide_fetch.py md` / `html` / `clean`（docstring 参照。4 req/s 以下、429 は待って再試行） |
| `data/toc/`（約 30 MB、`toc.json` 314 件） | Learn から取得した目次 | `toc.json` の URL 一覧を `a_fetch.py <urls.txt> <out_dir> 8 0.125 <log.tsv>` で取得（`phase0-A.md` の実行記録。URL 一覧は `a_landing_meta.py` が出す） |
| `data/hub/`（約 0.5 MB） | Learn の製品ハブ・breadcrumb の取得物とその集計 | ハブの Markdown 本文を `a_fetch.py` で、`articles/index.yml` を `MicrosoftDocs/azure-docs` から取り直し、`a_hub_products.py <index.yml> <hub.md> <out.tsv>` |
| `data/rest_ops.tsv`（約 7.7 MB） | specs から作る大きな派生表 | `rest_inventory.py <specs>/specification data/rest_providers.tsv data/rest_ops.tsv` |
| `data/az_commands.tsv`（約 1.0 MB） | docs-cli の YAML から作る大きな派生表 | `az_inventory.py <docscli YAML root> data/az_groups.tsv data/az_commands.tsv [data/az_core_commands.tsv]` |
| `data/az_core_commands.tsv`（約 0.28 MB、6,272 行） | venv の azure-cli から作る派生表（1 PR の行数上限を超える） | `az_dump.py data/az_core_commands.tsv`（venv の python で、`HOME` / `AZURE_CONFIG_DIR` / `AZURE_EXTENSION_DIR` を scratch 配下に向けて実行） |
| `data/rbac_ops.tsv`（約 2.0 MB） | azure-docs の RBAC 記事から作る大きな派生表 | `rbac_inventory.py <azdocs>/articles/role-based-access-control data/rbac_roles.tsv data/rbac_ops_by_provider.tsv data/rbac_ops.tsv` |
| `data/gen_measure*.tsv` / `*.txt`、`data/rest_measure.tsv`、`data/selftest_checks.txt` | 試作・計測の出力（`estimate2.py` / `estimate.py` が読む） | `gen_sample.py` / `rest_measure.py`、自己テストの再実行 |
| `data/a_fetch_*.tsv`、`data/a_landing*.tsv`、`data/a_ratelimit_*.tsv`、`data/a_code_parity*.tsv`、`data/a_md_html_parity.tsv` | Phase 0 の取得ログ・ランディングページのメタ情報・計測結果 | `a_fetch.py` / `a_landing_meta.py` / `a_code_parity.py` / `a_md_html_parity.py` |
| `data/secret_allow.tsv` | 許可する値の sha256 に加えて値の形（英大文字→A 等）と長さを持ち、辞書語の値は sha256 から逆算できる（例示パスワードを含む） | Azure の作業を再開するときに、利用者が確認した値から作り直す（`secret_shapes.py` が候補を書き、`secret_review.py` で確認する）。それまで `secret_gate.py` は Azure の例示値を許可せず、すべて要確認として報告する |
| `data/secret_held.tsv`、`out/gen3-secret-review.tsv` | 秘密情報に似た値の確認用（マスク済みでも保管しない） | 生成後に `secret_shapes.py` / `secret_review.py` で作り直す |
| `lic/`（約 3.6 MB） | 各上流リポジトリの LICENSE / NOTICE の取得物 | 上記 pin の各リポジトリから LICENSE / NOTICE を取り直す（`make_license.py` が読む） |
| `evidence-A/`、`estimate*.txt` | Phase 0 part A の実行ログ・見積もりの出力 | `estimate.py` / `estimate2.py` を再実行 |
| `out/`（約 1 GB） | 生成物（`gen1`〜`gen7`）・検査結果・unit の試作 | `gen_all.sh <OUT>` → `run_checks.sh <OUT>`、`plan_units.py` / `unit_tree.py` |
| `__pycache__/`、`tools/backup/`、`tools/bak/`、`data/backup/`、`*.bak*` | キャッシュ・作業中の退避 | 不要 |

## 既知の制約

- `tools/run_checks.sh` は、生成物に `references/rest/`・`references/cli/`・`references/rbac/` があるときだけ `check_coverage.py` で網羅を照合する。担当が割り当てられたディレクトリが丸ごと無いと照合そのものが飛ばされ、`check_coverage.py assign` も生成ページの有無は見ないため、欠落を見逃す。再開時は割り当て表（`data/assign_kind.tsv`）の担当ごとに `check_coverage.py rest|az|rbac <data> <assign_kind.tsv> <OUT> <skill>` を手で実行し、ディレクトリの欠落も含めて確かめる
- `tools/secret_gate.py` の `allowlisted_only()` / `matched_values()` は AWS 由来の規則（`key` / `akid` / `secret40`）だけを見て、Azure の規則（`azkey88` / `connstr` / `entra_secret` / `jwt`）は見ない。`scan_line()` は Azure の規則も見るが、この 2 関数を例示値の公開判定に使うと Azure の資格情報の形を見落とすため、再開時は Azure の規則の一致値にも同じ判定を足すか、AWS 専用として使う
- `tools/a_services.py` は公開ミラーのリポジトリ一覧に名前があるだけで tier 1 と判定し、ライセンス列（none や空）を見ない。`tools/doc_sources.py` はこの場合を tier 2 とするため判定が食い違いうる。再開時は `data/services.tsv` の tier 1 の行のライセンスを手で確かめる
- `tools/check_skills.py` は出典 URL が分類表（`data/services.tsv`）のどの接頭辞にも一致しないと tier を None にし、ライセンス検査を通す（tier 不明は転記しないという契約に反する）。再開時は分類表に無い出典を持つページが無いことを別に確かめる
- `tools/secret_review.py` は要確認の一覧に、鍵名付きの値（`key`）と接続文字列（`connstr`）のヒットだけを載せる。`azkey88` / `entra_secret` / `jwt` / `akid` / `secret40` のヒットは `scan_line()` で検出しても一覧から落ちるため、再開時は `secret_gate.py` の `REVIEW` 行と突き合わせる
- `tools/guide_fetch.py` は取得後の最終 URL のロケール（en-us）は確かめるが、リダイレクト先のホストが learn.microsoft.com かどうかは確かめない。再開時は取得ログ（`final_url` 列）のホストを確かめる
- `tools/guide_check_unit.py` はフェンスの言語名に `#` を含めないため ```` ```c# ```` を `c` と読み、対象外言語の検査をすり抜ける。また出典 URL を比べる前にクエリ（`?view=`）を落とすため版指定の欠落・食い違いを検出せず、`No official example` 行があれば入力範囲に残すべきコードがあっても通す
- `tools/guide_clean_page.py` は `--moniker` だけを指定すると、`::: zone pivot` の開始マーカーを出したまま閉じマーカー（`<!-- end -->`）を出さないことがある。後段の `guide_scope_lines.py` の範囲判定がずれるため、版付きページは整形結果を目で確かめる
- `tools/guide_units.py` は長いページを分割するとき、コードブロックの閉じフェンスの直前で切ることがある（閉じフェンスだけが次の part に入る）
- `tools/gen_rest.py` は `allOf` / `oneOf` / `anyOf` の要素にあるインラインの object を同じ名前で登録するため、複数あると最初の型だけが残り、後続の型のプロパティが生成ページから落ちる
- `tools/selftest_gen_checks.py` の `SPEC_ROOT` はプレースホルダー（`<SCRATCH>`）のため、復元手順で置き換えるまで自己テストは動かない
- `tools/guide_check_unit.py` は、統合扱いで出力ページの無い入力ページについて、別のページのどこかにその URL があれば以降の検証を飛ばす（統合先の Notes の出典情報や内容の対応は確かめない）
- `tools/guide_units.py` は同じ原本（`source_repo` と `source_path`）のページを重複としてまとめるため、同じ原本を別の `?view=` で取得したページの一方が除外される
- `data/` の割り当て表には未整理の食い違いがある。`Microsoft.AzureFleet` は `assign_providers.tsv` で `azure-networking`、`assign_sdk.tsv` で `azure-virtual-machines`。`assign_providers.tsv` に同じ spec の親子パスの重複行（`anyscale`・`digitalassets`・`Microsoft.GuestConfiguration/Inventory`）がある。`assign_sdk.tsv` には `assign_providers.tsv` との除外判定の食い違いや JS / Python 間の割り当ての食い違いがある。`assign_rbac_roles.tsv` には除外（`OUT`）のサービスの組み込みロールが共通アクション経由で対象スキルに入っている行がある。再開時に割り当て表を突き合わせて整理してから生成する
- `data/rp_map.tsv` は Learn の表をそのまま取り込んだため、`service` 列に文字化け（`AzureÂ Database for MySQL`）、`namespace` 列に注記（` - registered by default`、`(Azure API for FHIR)` など）が残っている。`data/sdk_packages.tsv` は `@azure/arm-*` だけを mgmt と判定したため、`@azure-rest/arm-*` の 5 件が `plane` 列で `data` になっている。再開時に正規化してから照合に使う
- `out/units-v7/ISSUE_TEMPLATE.md` と `tools/guide_issue_template.md` は、当時のエージェント作業用テンプレートの写しで、レビュー指摘の扱いなど当時の運用の指示を含む。このリポジトリのどの仕組みからも実行・読み込みはされない。再利用する前に現行の規則に合わせて書き直す

## 秘密情報ゲートについて

`tools/secret_gate.py` は AWS 版を元にした秘密情報ゲートで、許可リストとして AWS の公開ドキュメントの例示キー（`EXAMPLE` を含む値）だけを持つ。このファイル自身をゲートに通すと、`NOT_SECRET_TOKEN = {...` の行が鍵名の規則に 1 件当たる（誤検出）。この 1 件は利用者の判断で許容しており、それ以外の保管ファイルのヒットは 0 件。

## ファイル一覧

- ルートのメモ: `decisions.md`（ユーザー決定）、`layout.md`（生成の書式）、`phase0-A.md` / `phase0-B.md` / `phase0-summary.md`（Phase 0 の報告）、
  `phase1-guides.md`（ガイドの棚卸しと unit）、`brief-gen.md` / `brief-guides.md` / `brief-phase0-A.md` / `brief-phase0-B.md` / `brief-phase0-common.md`（サブエージェントへの指示書）
- `tools/` の Phase 0 part A（`a_*.py`）: 取得・ランディングページ・TOC・サービス表・担当割り当て・旧名・終了告知の引用
- `tools/` の棚卸し: `rest_inventory.py`、`az_dump.py`、`az_inventory.py`、`rbac_inventory.py`、`sdk_inventory.py`、`doc_sources.py`、`rest_measure.py`
- `tools/` の機械生成: `gen_all.sh`、`gen_rest.py`、`gen_az.py`、`gen_az_census.py`、`gen_rbac.py`、`gen_index.py`、`gen_azurerm.py`、`gen_common.py`、`gen_sample.py`、`make_license.py`、`clean_page.py`、`html2text.py`、`split_sections.py`
- `tools/` の検査: `run_checks.sh`、`check_skills.py`、`check_coverage.py`、`check_gen_counts.py`、`check_links.py`、`check_placeholders.py`、`selftest_checks.py`、`selftest_gen_checks.py`、`secret_feed.py`、`secret_gate.py`、`secret_shapes.py`、`secret_review.py`、`markdownlint.jsonc`
- `tools/` のガイド: `guide_inventory.py`、`guide_fetch.py`、`guide_clean_page.py`、`guide_code_parity.py`、`guide_mirror_check.py`、`guide_page_tiers.py`、`guide_ratio.py`、`guide_report_tables.py`、`guide_scope_lines.py`、`guide_units.py`、`guide_check_unit.py`、`guide_issue_template.md`
- `tools/` の PR 単位（unit）と見積もり: `plan_units.py`、`simulate_units.py`、`unit_tree.py`、`mark_held_units.py`、`make_assign_b.py`、`make_assign_from_a.py`、`estimate.py`、`estimate2.py`
- `out/`: `units-v7/ISSUE_TEMPLATE.md`・`units-v7/FILING.tsv`（起票用のテンプレートと一覧）、`units-v7.status.txt`、`units-v7.held.txt`（秘密情報の確認待ちで保留中の unit）
- `data/` の割り当て表: `assign.tsv`、`assign_az.tsv`、`assign_b.tsv`、`assign_consistency.tsv`、`assign_kind.tsv`、`assign_providers.tsv`、`assign_rbac_ops.tsv`、`assign_rbac_roles.tsv`、`assign_sdk.tsv`
- `data/` のサービス表と判断データ: `services.tsv`、`services_raw.tsv`、`old_names.tsv`、`retirements.tsv`、`rp_map.tsv`、`doc_sources.tsv`、`check_allow.tsv`
- `data/` の棚卸しの小さな派生表: `rest_providers.tsv`、`rbac_roles.tsv`、`rbac_ops_by_provider.tsv`、`az_groups.tsv`、`sdk_packages.tsv`、`sdk_rust_cargo_versions.txt`、`tool_versions.tsv`
- `data/` の名前・衝突の確認: `planned_names.txt`、`name_check.tsv`、`builtin_skill_ids.tsv`、`official_skill_names.tsv`、`official_skill_repos_sha.tsv`、`keyword_collisions.tsv`
- `data/` のその他: `a_toc_nodes.tsv`、`a_toc_override.tsv`、`a_merged_children.tsv`、`a_rename_quotes.tsv`、`a_retire_quotes_pages.tsv`、`a_retire_quotes_prev.tsv`、`microsoftdocs_public_repos.tsv`、`lic_sample_pages_meta.txt`

## 関連

- `docs/azure-skills.md`（計画の経緯と再開手順）
- トラッキング issue #2280
