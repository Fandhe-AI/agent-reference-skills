# tools/gcp — GCP スキルの生成ツールの保管

GCP スキル（`gcp-*`）の作業ディレクトリ `_/tools/gcp/` の 2026-12-11 時点のスナップショット。
`_/` は gitignore 対象のため、ローカルの `_/` が失われても既存の `gcp-*` スキルを更新できる（機械生成ページの再生成、`/update-skill` の作業、検査の再実行）よう、ツールと小さな判断データだけをリポジトリに置く。`tools/azure/`・`tools/aws/` と同じ扱い。

- 中身は作業時のファイルを無加工でコピーしたもの（コード・メモ・表とも編集なし）。例外は下記「パスのプレースホルダー」の置き換えだけ
- 配布スキル（`skills/`）ではなく、`npx skills add` の対象外
- このディレクトリから直接実行する想定ではない。下記の手順で `_/tools/gcp/` へ戻してから使う

## 復元手順

リポジトリのルートで、このディレクトリの中身を `_/tools/gcp/` へコピーする（`README.md` は不要）。

```bash
mkdir -p _/tools/gcp
cp -Rp tools/gcp/. _/tools/gcp/
rm _/tools/gcp/README.md
```

保管したファイルでは作業環境の絶対パスをプレースホルダーに置き換えてある（下記「パスのプレースホルダー」）。コピーした後、`SCRATCH` を自分の scratch ディレクトリにして、次の `python3` で実際のパスに戻す（`sed -i` は macOS と GNU で引数が違うため使わない）。`MEMORY_DIR` はメモ中の参照先（Claude Code の auto memory のディレクトリ）で、実行には使わない。

```bash
REPO_ROOT="$(git rev-parse --show-toplevel)" SCRATCH="/path/to/scratch" MEMORY_DIR="/path/to/memory" python3 -I - <<'PY'
import os, pathlib
rep = {"<REPO_ROOT>": os.environ["REPO_ROOT"], "<SCRATCH>": os.environ["SCRATCH"],
       "<MEMORY_DIR>": os.environ["MEMORY_DIR"], "<HOME>": os.path.expanduser("~")}
for p in pathlib.Path(os.environ["REPO_ROOT"], "_/tools/gcp").rglob("*"):
    if not p.is_file():
        continue
    try:
        t = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    n = t
    for k, v in rep.items():
        n = n.replace(k, v)
    if n != t:
        p.write_text(n, encoding="utf-8")
        print("replaced:", p)
PY
```

その後、下記「除外したもの」の再取得・再生成を行う。

## パスのプレースホルダー

リポジトリは公開のため、作業環境の絶対パス（作業者のアカウント名を含む）は保管時にプレースホルダーへ置き換えた。置き換えはこの点だけで、ほかの内容は変えていない。

| プレースホルダー | 意味 |
| --- | --- |
| `<REPO_ROOT>` | リポジトリのルート（メモ・スクリプト中の `R`）。`G` は `<REPO_ROOT>/_/tools/gcp` |
| `<SCRATCH>` | セッション用の scratchpad（スクリプト中の `S` / `W` / `SS`）。同梱 gcloud（`<SCRATCH>/gcp/sdk593/`）と help のキャッシュ、取得物を置いた |
| `<MEMORY_DIR>` | Claude Code の auto memory のディレクトリ（`durable/leftovers/brief-common.md` の 1 か所のみ） |
| `<HOME>` | 作業者のホームディレクトリ |

プレースホルダーを含むファイルは 107 件で、ルートの `make_pr.py` と、`durable/` 配下のシェルスクリプト・Python・メモ（`durable/bin/g1.sh`・`durable/regen/bin/gen_all.sh`・`durable/sap/bin/sap_chain.sh` など）。
シェルスクリプトと Python はプレースホルダーのままでは動かないため、上の復元手順で必ず置き換える。

## `/update-skill` での使い方

### どのツールがどのカテゴリを作るか

| ツール | 生成・検査するもの | 対象スキル |
| --- | --- | --- |
| `gen_machine.py` | `references/gcloud/`（`gcp-cli` は `commands/`。`gcloud help` の verbatim）・`references/rest/`・`references/rest-schemas/`（Discovery document）・`references/iam/`（roles-permissions）。担当は `product_map.py`（IAM サービス・Discovery API → スキル）と `group_map.py`（gcloud グループ → スキル） | 機械生成カテゴリを持つ全 `gcp-*` |
| `add_runnable.py`・`rerun_runnable.py` | gcloud ページの help の例に実行可能な Adapted 版と Notes を足す（`HELP_TEXT_FIXES`・`PAGE_NOTES`・`WARN` などの訂正表） | 同上（`gen_machine.py` の後に当てる） |
| `add_options_table.py`・`gcloud_readme_counts.py`・`add_preview_examples.py` | gcloud ページの `## Options / Props` 表、README のコマンド数、alpha / beta の例 | 同上 |
| `gen_index.py` | `gcp-services-index` の references（製品 → 担当スキル・gcloud グループ・IAM role prefix・旧名・Lifecycle・対象外） | `gcp-services-index` |
| `gen_sqlref.py` | GoogleSQL の関数・構文・INFORMATION_SCHEMA・BigQuery ML の SQL・GQL・legacy SQL・bq CLI・Dataform CLI（訂正は `SQL_FIXES`） | `gcp-bigquery` |
| `gen_oneofs.py` | `data/oneofs.json`（proto の oneof → REST スキーマ表の「同時に指定できるのは 1 つまで」） | `gen_machine.py` の入力 |
| `check_gcp_skills.py` | 構造検査（frontmatter・description・禁止 lead word・旧名・`source:` と fenced code・`.md.txt` 残存・ルート外リンク） | 全 `gcp-*` |
| `check_gcp_coverage.py` | 網羅照合（gcloud コマンド・REST method id・IAM role の欠落、割り当て表の孤児） | 全 `gcp-*` |
| `fetch_guides.sh`・`clean_twin.py`・`bin/curl` | 手書きガイドの `docs.cloud.google.com/<path>.md.txt` twin の取得と整形（`bin/curl` は名前解決の不調の回避） | 手書きガイド |
| `pr_plan.py`・`plan_all.py`・`partial_skill.py`・`partial_readme.py`・`make_pr.py`・`pr_status.py` | 生成物・手書きを 1 PR ~4,500 行に詰める計画、部分版 SKILL.md / README、PR の作成と状態確認 | 分割 PR |
| `durable/regen/bin/gen_all.sh`（`durable/regen/bin/skills.tsv`） | 全 `gcp-*` の `gen_machine.py` の一括実行（スキルごとの help の取得日を渡す） | 全 `gcp-*` |
| `durable/bin/g1.sh`・`g2.sh` | 同梱 gcloud 593.0.0 のラッパー（`HOME`・`CLOUDSDK_CONFIG` を scratch に向け、SDK や設定を変えるコマンドを止める）。help の例のパース検査に使う | 検査 |
| `durable/bin/` のその他・`durable/<ファミリー>/` の `*-tools`・`machine-tools`・`prepr-tools`・`durable/sap/bin`・`durable/tools/bigquery-tools` | 各波の手書き・生成の補助（twin の取得、選定、lifecycle の書き込み、PR 前の点検、分割 PR の連鎖、スレッドの返信・解決） | 各ファミリー |
| `durable/bin-2026-12-01/secret_gate.py` | 秘密情報ゲート（GCP 版。差分を stdin で読み、値は表示しない） | 全差分 |

使い方は各ツールの docstring と、`durable/carryover.md`（ファミリー横断の持ち越し）・`durable/leftovers/`（再生成の計測・手書きの残作業の指示書と報告）・`durable/sap/decisions.md` を参照する。

### pin した出典

`CLAUDE.md` の `gcp-*` の項と各スキルの SKILL.md に記載の pin:

| 出典 | pin | 用途 |
| --- | --- | --- |
| 同梱 gcloud（Google Cloud CLI） | 593.0.0（`gen_machine.py` の `GCLOUD_VER`）。`gcloud meta generate-help-docs --help-text-dir` の出力を `HELP` に渡す。取得日はスキルごとに `GCP_HELP_DATE`（`durable/regen/bin/skills.tsv`） | `references/gcloud/`・`commands/`、help の例のパース検査 |
| Discovery document | `google-api-python-client` v2.202.0、commit `ff2498706a01b02e92e687e892d14c84772c5107`（`gen_machine.py` の `DISC_PIN`）。同梱の `discovery_cache/documents` | `references/rest/`・`rest-schemas/` |
| IAM roles and permissions | `docs.cloud.google.com/iam/docs/roles-permissions/<service>` の twin、取得 2026-11-14（`gen_machine.py` の `DATE`） | `references/iam/` |
| `googleapis/googleapis` | commit `97f6460c3558c1435d7fd001a9251f8df058ae2f`（`SRC_FIX`・REST_ERRATA の根拠、`gen_oneofs.py`） | Discovery が落とした記述の訂正、oneof |
| 手書きガイドの twin | `docs.cloud.google.com/<path>.md.txt`。URL に版が無いため取得日で pin（スキル・波ごとに 2026-11-14〜2026-12-01。各ページの `source:` と `## Notes`） | 手書きガイド |
| BigQuery の SQL リファレンス | twin と HTML（`gen_sqlref.py --fetched`）。取得日は `gcp-bigquery` の各ページ | `gcp-bigquery` の機械変換ページ |
| クライアントライブラリ | タグ固定の GitHub README と docs.rs の版付きソース（`gcp-client-libraries` の SKILL.md） | `gcp-client-libraries` |

### 再生成の流れ

1. 復元手順のあと、gcloud 593.0.0 を scratch に展開し（`<SCRATCH>/gcp/sdk593/google-cloud-sdk/`）、`gcloud meta generate-help-docs --help-text-dir <dir>` で help を出す（`durable/bin/g1.sh` 経由。`HOME` を scratch に向ける）
2. `google-api-python-client` v2.202.0 の Discovery document を `data/discovery/` に、IAM の roles-permissions の twin を `data/iam_pages/` に置き、`gcloud` のコマンド一覧を `data/cmds.txt` に作る（`check_gcp_coverage.py` の docstring）
3. `HELP=<help dir> python3 -I gen_machine.py <skill> <out root>`（全スキルは `durable/regen/bin/gen_all.sh <out root>`）→ `add_runnable.py` → `add_options_table.py` → `gcloud_readme_counts.py`
4. `check_gcp_skills.py`・`check_gcp_coverage.py`・秘密情報ゲート・markdownlint で検査し、`skills/gcp-*` と差分を取って `pr_plan.py` → `make_pr.py` で分割 PR にする

## 除外したもの

| 対象 | 除外理由 | 再取得・再生成 |
| --- | --- | --- |
| `data/discovery/`（約 100 MB） | pin した `google-api-python-client` 同梱の Discovery document | v2.202.0（commit `ff24987`）の `googleapiclient/discovery_cache/documents/` を写す。名前の一覧 `data/discovery_names.txt` は収録 |
| `data/iam_pages/`（約 34 MB） | roles-permissions の twin の取得物 | `fetch_guides.sh` と同じ方法で `iam/docs/roles-permissions/<service>` を取り直す（一覧 `data/iam_names.txt` は収録） |
| `data/cmds.txt`（約 0.9 MB） | 同梱 gcloud のコマンド一覧（大きな派生物） | 同梱 gcloud 593.0.0 の help から作り直す（グループ別の件数 `data/groups.tsv` は収録） |
| `durable/help593/`・`durable/surface593/`・`durable/*/help/`・`durable/*/prevhelp*/` | 同梱 gcloud の help と surface の取得物 | 上の手順 1 |
| `durable/*/*-twin*/`・`durable/*/*-nav/`・`durable/*/*-pool/`・`durable/guides/`・`durable/sap/sap-twin/` | 手書きガイドの twin・ナビゲーション・候補の取得物 | `fetch_guides.sh`、各 `*-tools/fetch_twins.sh` |
| `hand/`・`handA/` | 公開済みの手書きページの原本（`skills/gcp-*` に同じ内容がある） | 不要 |
| `out/`・`durable/*/gen-bak*/`・`durable/*/raw-gen/`・`durable/*/out-pre*/`・`durable/apimig/final/` | 生成物と、その退避 | 上の「再生成の流れ」 |
| `durable/*/*-scopes/`・`*-tools` 内の選定表（`sm-*.tsv`・`union*.tsv`・`navtree.tsv` など）・`durable/sap/` のプラン・ログ・差分 | 公開済みの手書きガイドを選んだときの作業データと実行記録 | 公開済みのため不要。選び直すときは各 `*-tools` のスクリプトを再実行する |
| `durable/*/machine-checks/`・`durable/regen/` の計測（`measure-*.json`・`regress-*.tsv`・`pack-*.md`）・`durable/prevhelp-agent-platform.cmds.txt` | 検査結果・計測・実行記録 | 各スクリプトを再実行する |
| `durable/apimig/apimig-tools/catdef.py` | 保管の条件の文字列検査（作業者のアカウント名の文字列）が、カテゴリ定義の中のページ名（Service Infrastructure の テナンシーユニット の管理ページ。英単語の一部が一致する）に当たる（誤検出）ため収録しない | apimig の手書きページのカテゴリ定義で、再生成には不要。公開済みの `gcp-api-management` などのカテゴリ構成が同じ内容を表す |
| `agent-ids.md`（`durable/leftovers/`・`durable/sap/`） | 作業セッションのサブエージェント ID | 不要 |
| `bak-leftover/`・`durable/bak1265/`・`durable/architecture/_superseded-1/`・`durable/*/hand-snap*/`・`durable/apimig/apimig-tools-checkpoint1/`・`durable/apimig/snap-precheck/`・`__pycache__/`・`*.bak*`・`*.cover` | 作業中の退避・キャッシュ・カバレッジ | 不要 |

## 既知の制約

- `add_runnable.py`（約 700 KB）と `gen_sqlref.py`（約 660 KB）は、秘密情報ゲートが訂正表の中の例示値（gcloud の help にあるパスワードのフラグの例示値、KMS 鍵のリソース名のプレースホルダー、BigQuery ML の構文にあるトークンのオプションなど）を鍵名・鍵の形の規則に当てる（誤検出）。`add_runnable.py` は、ほかに作業者のアカウント名の文字列検査も単一テナントノード（sole-tenant）のページ名の英単語の一部に当たる。保管の条件（ヒット 0 件）を満たさないため、利用者の判断が出るまで収録を保留している。収録するまでは、gcloud ページの実行可能な例の追記（`add_runnable.py`）と `gcp-bigquery` の SQL リファレンスの機械変換（`gen_sqlref.py`）は再生成できない。`add_runnable.py` を読み込む `add_options_table.py`・`add_preview_examples.py`・`rerun_runnable.py` と、`durable/` の一部のスクリプト（`durable/regen/bin/post_all.sh`・各波の `regen_*.sh` など）も動かない。`gen_machine.py` は単独で動くが、出力は公開済みのページ（実行可能な例・`## Options / Props` の表を足した後のもの）と一致しない
- `durable/` は、各波のツールディレクトリのコード（`.py` / `.sh`）と少数のメモ（`carryover.md`・`leftovers/` の指示書と報告・`sap/decisions.md`・`sap/brief-sap-*.md`）だけを収録した。ツールが読む作業データ（選定表・スコープ・twin）は収録していないため、ファミリー別のスクリプトの多くはそのままでは動かない。生成器（ルートの `gen_machine.py` ほか）と検査は動く
- `durable/bin-scratch/` と `durable/bin-2026-12-01/` は `durable/bin/` の古い版・日付付きの写しを含む（同名で内容が違うものがある）。新しいものは `durable/bin/` を使い、秘密情報ゲートは `durable/carryover.md` のとおり `durable/bin-2026-12-01/secret_gate.py` を使う
- `durable/regen/bin/gen_all.sh` は help のキャッシュ（`<SCRATCH>/gcp-left/regen/help`）を前提にする。保管していないため、再生成の流れの手順 1 で作り直してから渡す
- `CLAUDE.md` の `gcp-*` の項にある「収録済みの他の `gcp-*` スキルには未反映で、次回再生成で反映する」規則は、保管した生成器には入っているが `skills/` の既存ページには未反映（`durable/carryover.md`・`durable/leftovers/report-regen.md` に後退 30 件の記録）

## ファイル一覧

- ルートの生成器: `gen_machine.py`、`gen_index.py`、`gen_oneofs.py`、`product_map.py`、`group_map.py`（`gen_sqlref.py` は収録を保留中。「既知の制約」参照）
- ルートの後処理: `rerun_runnable.py`、`add_options_table.py`、`add_preview_examples.py`、`gcloud_readme_counts.py`（`add_runnable.py` は収録を保留中）
- ルートの検査: `check_gcp_skills.py`、`check_gcp_coverage.py`
- ルートの取得: `fetch_guides.sh`、`clean_twin.py`、`bin/curl`
- ルートの分割 PR: `pr_plan.py`、`plan_all.py`、`partial_skill.py`、`partial_readme.py`、`make_pr.py`、`pr_status.py`
- `sap/gen_cert_table.py`（SAP 認定マシンタイプの表の生成）
- `data/`: `groups.tsv`（gcloud グループ別のコマンド数）、`discovery_names.txt`、`iam_names.txt`、`lifecycle.json`（製品・API の終了・非推奨の告知の引用）、`oneofs.json`
- `durable/`: `carryover.md`、`leftovers/`（`brief-*.md`・`report-*.md`）、`regen/bin/`・`regen/tools/`（全再生成の計測）、`bin/`・`bin-2026-12-01/`・`bin-scratch/`（共通の補助スクリプト）、
  `agent-platform/`・`agent-platform-ml/`・`ai-apis/`・`apimig/`・`architecture/`・`data-pipelines/`・`sap/`・`sap-phase0/`・`tools/bigquery-tools/`（各波のツール）

## 関連

- `tools/azure/README.md`・`tools/aws/README.md`（同じ方式の先例）
- `CLAUDE.md` の `gcp-*` の項（生成器の規則・pin・分割 PR の経緯）
