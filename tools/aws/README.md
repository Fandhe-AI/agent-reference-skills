# tools/aws — AWS スキルの生成ツールの保管

AWS スキル（`aws-*`）の作業ディレクトリ `_/tools/aws/` のスナップショット。2026-12-21 に更新した分（下記）以外の `tools/` と `data/` は 2026-12-17 の生成物 gen85（機械生成 27 スキル）の時点、ルートのメモ・表は 2026-12-11 時点（gen85 の時点でも作業ディレクトリと同じ内容）。ただし `iam-no-example.txt` は `data/iam-twins/noex.tsv` に合わせた版（下記の 2026-12-24）。
`_/` は gitignore 対象のため、ローカルの `_/` が失われても既存の `aws-*` スキルを更新できる（機械生成ページの再生成、`/update-skill` の作業、検査の再実行）よう、ツールと小さな判断データだけをリポジトリに置く。`tools/azure/` と同じ扱い。

2026-12-21 に 2 本の PR（A: API ページの生成器・検査と判断データ、B: IAM ページの生成器・データと errata）で更新した。`tools/` と `data/` のうち取り込んだものは A が gen129、B が gen130 の版（`data/iam-twins/`・`data/iam_notes.tsv`・`iam-no-example.txt` は mpa の公式例を載せる gen131 の版）（A と B の対象ファイルの一覧は各 PR の本文）。取り込んでいない `tools/` の補助スクリプトと、ルートのメモ・表は gen85 の時点のまま。

2026-12-23 に、生成器と判断データを新しい pin（下の「pin した出典」）へ更新した。`skills/aws-*` は内容差分のあるサービスのページだけを再生成したため、直前の pin（api-models-aws `5f678016…`・botocore 1.44.15・CLI v2 2.42.7・SAR 取得 2026-12-01）のページも残る。

2026-12-24 に、`data/errata.tsv`・`review_notes.tsv`・`iam_notes.tsv`、`data/iam-twins/` の `picks.tsv`・`noex.tsv`・`links-extra.tsv`・`exclude-fences.tsv`、`iam-no-example.txt`、`tools/gen_ops.py` を作業ディレクトリの版にそろえた（`data/iam-twins/` と `iam-no-example.txt` は gen131 の版ではなくこの日の版）。同じ日の 2 回目の同期で、`review_notes.tsv`・`iam_notes.tsv`・`picks.tsv`・`noex.tsv`・`iam-no-example.txt` を更新し、`unpublished.tsv` から例の見つかった 3 行を除き、`data/iam-twins/pinned.tsv`・`noex-text.tsv` と、これらを読む `tools/gen_iam.py`・`iam_twins.py`・`fence_audit.py`・`verify_twin_snippets.py` を加えた。

2026-12-26 に、生成器と検査を次の pin へ更新した（下の「pin した出典」）。`skills/aws-*` は内容差分のある 8 スキルのサービスだけを再生成したため、2 世代前までの pin のページが残る。あわせて、上流が削除したモデル（`data/removed_models.tsv`: `proton`・`lookoutequipment`）のページを残す `tools/retain_removed.py`、ほぼ 1 ページ分の節を別ページへ移さない `gen_ops.pin_pages` の修正と `tools/pin_pages_selftest.py` を加えた。`data/errata.tsv` には cognito の 2 operation の行を足した（照合する写しは `data/errata-src/` に置く）。

- `noex.tsv` の `none` は「SAR の "using IAM" リンク先とそのリンク 1 段、IAM User Guide」しか見ていない。「サービス自身の docs に例が無い」の根拠にする前に、そのサービスの全ガイドの全ページを確かめ、見つかったページは `links-extra.tsv` に足して選び直す。
- `iam_twins.py pick` には `--extra-links`・`--exclude-fences`・`--alias`・`--unpublished`・`--successor` に加えて `--indented-fences amplify,amplifygen3,backup,cloudsearch` を渡す（`backup` の例は字下げした fence）。収録の `picks.tsv`・`noex.tsv` は 1 回の実行の出力ではない（2026-12-23 に増えた prefix などは別に選んで追記した）。収録の `plan.tsv` にはその prefix の一部が無く、そのまま渡すと `backup-external` で止まる。下の差は、使う `sar_full.md` から `iam_twins.py plan` で作り直した `<plan.tsv>` を渡した結果。
- `pinned.tsv` は、手で選んで Service Authorization Reference と照合した例（列 `prefix`・`url`・`start`・`end`・`sha256`・`label`・`lang`・`strip`）。`iam_twins.py pick --pinned data/iam-twins/pinned.tsv` で渡すと、その prefix は自動で選ばずこの行範囲を使う（本文の sha256 が変わっているか、秘密情報の検査 `allowlisted_only` を通らなければ止まる）。`label` は identity-based でない例や断片の説明、`lang` は fence の言語、`strip` の `line-numbers` は twin が付けた行番号だけを除く指定。
- `noex-text.tsv` は、全ガイドの全ページを確かめても例が無かった prefix の「No policy example」の行（確かめたガイドを名指しする）。`noex.tsv` の `kind`・`own_pages`・取得日は `pick` が候補として見た範囲の記録で、全ページの調査は反映しない。載っている prefix のページの文は `noex-text.tsv` を正とする。`gen_iam.py` は `pinned.tsv` と `noex-text.tsv` を `picks.tsv` と同じディレクトリから読む（無ければ使わない）。
- 作り直した結果と収録版の既知の差（2026-12-24、`--pinned` も渡した全件の実行）: `elasticfilesystem` の行は、同じ内容の twin が `9b0d6effcaf95018.md`（取得日 2026-12-23）になる。`iam-no-example.txt` の `backup-external` の行の文言も一致しない。`noex.tsv` は一致する。`flagged.tsv` は `finops-agent` の 1 行が増える。

- 中身は作業時のファイルを無加工でコピーしたもの（コード・メモ・表とも編集なし）。例外は下記「パスのプレースホルダー」の置き換えと、リポジトリ側だけで入った #3033 の `tools/check_skills.py` の変更（スキル直下の補助ファイル `coverage.md`・`layout.md`・`task-map.md`・`freshness.md` を日本語の検査から外し、件数の照合に含める）を gen85 の版に当て直したこと（作業ディレクトリの `check_skills.py` には入っていない）、`tools/check_skills.py` のライセンス検査が求める版を、渡した草案のフラグではなくスキルのページの中身で決めるようにしたこと（下の「直前までの pin の LICENSE 草案」）、`tools/run_checks.sh` が秘密情報ゲートの異常終了と対象 0 件を成功や要確認として扱わないようにしたこと、`tools/secret_gate.py` が差分の見出しと追加行を hunk の行数で分けるようにしたこと（どちらも自己テストは `tools/selftest_fail_closed.py`）、`tools/check_skills.py` に下の「LICENSE の全文照合の例外」を加え、`## Notes` の重複行の検査から markdownlint の制御コメントだけの行を除いたこと（2026-12-27。作業ディレクトリ側の `check_skills.py` にも同じ変更を当てる）
- 配布スキル（`skills/`）ではなく、`npx skills add` の対象外
- このディレクトリから直接実行する想定ではない。下記の手順で `_/tools/aws/` へ戻してから使う

## 復元手順

リポジトリのルートで、このディレクトリの中身を `_/tools/aws/` へコピーする（`README.md` は不要）。

```bash
mkdir -p _/tools/aws
cp -Rp tools/aws/. _/tools/aws/
rm _/tools/aws/README.md
```

保管したファイルでは作業環境の絶対パスをプレースホルダーに置き換えてある（下記「パスのプレースホルダー」）。コピーした後、`SCRATCH` を自分の scratch ディレクトリにして、次の `python3` で実際のパスに戻す（`sed -i` は macOS と GNU で引数が違うため使わない）。

```bash
REPO_ROOT="$(git rev-parse --show-toplevel)" SCRATCH="/path/to/scratch" python3 -I - <<'PY'
import os, pathlib
rep = {"<REPO_ROOT>": os.environ["REPO_ROOT"], "<SCRATCH>": os.environ["SCRATCH"], "<HOME>": os.path.expanduser("~")}
for p in pathlib.Path(os.environ["REPO_ROOT"], "_/tools/aws").rglob("*"):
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

このアーカイブは分割 PR #2422〜#2427（1/6〜6/6）と、README の追記 1 本で投入した。2026-12-17 に gen85 の時点へ更新した（分割 PR 2 本。生成器・検査ツールとそれが読む data の PR を先に、残りのツールと README の PR を後に入れる）。

その後、下記「除外したもの」の再取得・再生成を行う。

### botocore の handlers.py の写し（`tools/run_checks.sh` → `tools/check_skills.py --botocore-handlers`）

`data/botocore-1.45.8-handlers.py.txt`（69,306 B・1,803 行）は `boto/botocore` のタグ 1.45.8 の `botocore/handlers.py` を無加工で写したもの。収録しない。sha256 は `0a0391888da1f8b3778a04ae7545fb8e4d57e3dc8a0df77115f6745bafcf947d`（2026-12-26 に タグの raw と一致を確認）。

```bash
curl -sSL --fail -o _/tools/aws/data/botocore-1.45.8-handlers.py.txt \
  https://raw.githubusercontent.com/boto/botocore/1.45.8/botocore/handlers.py
shasum -a 256 _/tools/aws/data/botocore-1.45.8-handlers.py.txt
```

### 直前までの pin の LICENSE 草案（`tools/run_checks.sh` → `check_skills.py --prev-license-draft`・`--prev2-license-draft`）

`LICENSE.draft.prev.md`（1 世代前: botocore 1.45.7）と `LICENSE.draft.prev2.md`（2 世代前: botocore 1.44.15）は、その pin の `aws-*/LICENSE.md` のスキル名を `{{SKILL}}` に戻したもの。新しい pin のページが 1 つも無いスキルの `LICENSE.md` は、該当する世代の草案と照合する。収録しない。

`check_skills.py` が求める版は、`references/` の `api`・`iam-actions`・`cli-waiters`・`services` のページ（pin の SHA・botocore の版・SAR の取得日）で決まり、渡したフラグでは変わらない。これらのページが無いスキルは、`references/` 全体の pin の SHA・botocore の版で決まる（取得日は見ない。どれも無ければ 1.44.15）。その版の草案が渡されていなければ「草案との全文一致は未検査」が NG になる（見出しと `AWS does not endorse this skill.` の有無は検査する）。`--license-draft` だけを渡す `unit_tree.py`・`guide_check_unit.py` でも同じ。

```bash
git show d150ecfff98b:skills/aws-iam/LICENSE.md | sed '1s/(aws-iam)/({{SKILL}})/' > _/tools/aws/LICENSE.draft.prev.md
git show 368886548afa9300d2cafa498559ab10bf788c9d:skills/aws-iam/LICENSE.md | sed '1s/(aws-iam)/({{SKILL}})/' > _/tools/aws/LICENSE.draft.prev2.md
```

`run_checks.sh` の実行には、この 2 つの草案と上の `handlers.py` の写しが要る。

### LICENSE の全文照合の例外（`check_skills.py`、2026-12-27）

`LICENSE.md` は該当する世代の草案と全文一致が必要で、例外は次の 2 つだけ。

- **言い換え**（1.45.7 の版のみ）: 草案の次の 3 行の "at that commit" は、表の言い換えにしてよい（`LIC_REWORDS`）。どの commit かをレビューで明確にしたもの。行ごとに独立で、ほかの位置・文言は不一致になる。

  | 草案の行 | 許す言い換え |
  |---|---|
  | 3 章の `LICENSE` file of aws/api-models-aws | at the commit named on each page |
  | 4 章の `LICENSE.txt` | at the `1.45.7` commit / at the commit of the tag named on each page |
  | 4 章の NOTICE file of boto/botocore | at the `1.45.7` commit / at the commit of the tag named on each page |

- **6 章**: 次のスキルは、草案と完全一致する本体の後ろに、別の出典の帰属表示として表の見出しの 6 章が必須（`LIC_EXTRA`）。6 章が無い・見出しが違う・中身が空・後ろに別の章があれば NG。表に無いスキルの余分な章も NG。6 章の中身は機械照合しないので、変えるときは人が出典と突き合わせる。版が上がって見出しの版が変わるときは表も直す。

  | スキル | 6 章の見出し |
  |---|---|
  | `aws-cdk` | `## 6. AWS CDK construct library READMEs from aws-cdk-lib 2.278.0 and 2.279.0: Apache-2.0` |
  | `aws-cli` | `## 6. Text and commands from aws/credential-daemon: Apache-2.0` |
  | `aws-sdk-python` | `## 6. boto3 user guide from boto/boto3 1.45.7: Apache-2.0` |

## パスのプレースホルダー

リポジトリは公開のため、作業環境の絶対パス（作業者のアカウント名を含む）は保管時にプレースホルダーへ置き換えた。置き換えはこの点だけで、ほかの内容は変えていない。

| プレースホルダー | 意味 |
| --- | --- |
| `<REPO_ROOT>` | リポジトリのルート（メモ中の `R`）。`A` は `<REPO_ROOT>/_/tools/aws` |
| `<SCRATCH>` | セッション用の scratchpad（メモ中の `S`）。大きな clone・取得物を置いた |
| `<HOME>` | 作業者のホームディレクトリ |

プレースホルダーを含むファイル: `a-case-override.tsv`、`brief-gen-fix.md`、`brief-guides.md`、`brief-phase0-common.md`、`brief-trial-prep.md`、`phase0-A.md`、`tools/gen_index.py`（`A` の定義）、`tools/unit_tree.py`。
`tools/gen_index.py` と `tools/unit_tree.py` はプレースホルダーのままでは動かないため、上の復元手順で必ず置き換える。

## `/update-skill` での使い方

### どのツールがどのカテゴリを作るか

| ツール | 生成・検査するもの | 対象スキル |
| --- | --- | --- |
| `tools/gen_all.sh` | 下の 4 つ（`gen_ops.py`・`gen_iam.py`・`gen_index.py`・`make_license_draft.py`）を空のディレクトリへ全件実行する | 全 `aws-*` |
| `tools/gen_ops.py`（`md_ops.py`・`sar_md.py`・`service_map.py` を使う） | `references/api/<model id>/`（`README.md`・`operations-N.md`・`shapes-N.md`）と `references/api/README.md`。担当は `assign.tsv` / `service_map.py`。訂正・注記の入力は `data/` の `errata.tsv`・`example_fixes.tsv`・`review_notes.tsv`・`model_alias.tsv`・`model_notes.tsv`・`added_drop.tsv`・`refine_drop.tsv`・`refine_explicit.tsv` | `aws-*` の各スキル（`api` カテゴリ） |
| `tools/gen_iam.py`（`iam_twins.py` が選んだ `data/iam-twins/picks.tsv`・`noex.tsv`・`unpublished.tsv`・`successor.tsv`（後継サービスのガイドの例。`manifest.tsv` の取得日を使う）と `data/sar_fixes.tsv`・`data/added_drop.tsv`・`data/iam_notes.tsv`（`iam-actions` ページの Notes に足す行。根拠は `data/errata-src/` の保存した写しと照合）を使う） | `references/iam-actions/`。ポリシー例の無い prefix は `iam-no-example.txt` | `aws-*` の各スキル（`iam-actions` カテゴリ） |
| `tools/gen_index.py`・`tools/overview.py` | `aws-services-index/references/services/<id>.md` と索引 | `aws-services-index` |
| `tools/retain_removed.py`（`data/removed_models.tsv`） | 上流が削除したモデルを削除コミットの親から足し（`prepare`）、そのページを main の内容に戻して `## Notes` に 1 行足す（`pages`）。`gen_all.sh` が呼ぶ | 削除されたモデルのページ |
| `tools/gen_cli_waiters.py` | `aws <namespace> wait <waiter>` のページ | `aws-cli`（`references/cli-waiters/`） |
| `tools/make_license_draft.py` | `LICENSE.draft.md`（`aws-*/LICENSE.md` の草案。`--extra` でスキル別の `LICENSE.draft.aws-cdk.md` / `LICENSE.draft.aws-sdk-python.md`） | 全 `aws-*` |
| `tools/run_checks.sh` | 生成物 1 つに全検査（`check_skills.py`・`check_op_actions.py`・`check_doc_tokens.py`・`check_errata.py`・`fence_audit.py`・`verify_twin_snippets.py`・`sum_np_notes.py`・`check_json_leak.py`・`check_operations.py`・`compare_op_actions.py`・`secret_gate.py`・`pin_pages_selftest.py`）を新規実行する | 生成物 |
| `tools/unit_tree.py` | 機械生成の unit（PR 1 本分）を worktree に組み立てて検査する（`build` / `check`） | 生成物 → worktree |
| `tools/guide_inventory.py` → `guide_fetch.py` → `guide_scope_v2.py` / `guide_scope_v3.py` → `guide_units.py` → `guide_check_unit.py` | 手書きガイドの棚卸し・取得・範囲決め・unit 分割・出力の機械照合（`decisions-guides.md`・`brief-guides.md`） | 手書きガイドのカテゴリ |
| `tools/guide_w2.py` | 波 2・3 の手書きガイドの入力を 1 スキルずつ作る（`inventory` → `fetch` → `html` → `dochist` → `clean` → `rows`。書き込み先は `data/guides/w2/<skill>/` と `data/guides/pages/<skill>/` に限る） | 波 2・3 のスキルの手書きガイド |
| `tools/secret_gate.py` | 差分（stdin）または Markdown（`--files` / `--root`）の秘密情報パターン検査。値は表示しない。AWS 以外の鍵形式（`FORMATS`: GitHub・Google・Slack・PEM・JWT・`sk-`・URL 内の認証情報）は例外なしで報告する。手書きガイドの公式例（PEM の見出し行、プロキシの `username:password@`）も当たるため、該当行を確かめる。自己テストは `secret_gate_selftest.py <新しいディレクトリ>` | 全差分 |

使い方は各ツールの docstring（`python3 -I -c "import ast; print(ast.get_docstring(ast.parse(open('tools/<name>.py').read())))"`）と `phase0-B.md`・`decisions-guides.md` を参照する。

### pin した出典

`AGENTS.md` の `aws-*` の例外（機械生成ページの `references/api/` と `references/iam-actions/`）と、各スキルの SKILL.md「出典・ライセンス・改変」節の pin:

| 出典 | pin | 用途 |
| --- | --- | --- |
| `aws/api-models-aws`（Smithy JSON AST） | commit `2db75858fb106a3570a7f936172e785c7b2f12c1`（`tools/gen_ops.py` の `PIN`）。直前の pin `b62fee37db08daa9e8155b8217b59c755bf40ea0` と `5f67801665323ce243c208079783ed895324e99a`（2026-11-30）のページも残る | `references/api/`、`aws-services-index` |
| Service Authorization Reference の Markdown twin `full.md` と `llms.txt` | 取得 2026-12-26（`https://docs.aws.amazon.com/service-authorization/latest/reference/full.md`）。直前の取得 2026-12-23・2026-12-01 のページも残る | `references/iam-actions/`、IAM action の対応 |
| `boto/botocore` 1.45.8（直前の pin 1.45.7・1.44.15 のページも残る） | `service-2.json`（boto3 メソッド名）、`waiters-2.json`（waiter の照合）、`botocore/__init__.py` の `_xform_cache` | `gen_ops.py`・`gen_cli_waiters.py` |
| AWS CLI v2 command reference | 2.44.8、取得 2026-12-26（直前の 2.44.7・2.42.7 のページも残る。`aws-cli` の waiter ページは 2.44.7 のまま） | CLI コマンド名（`cli_commands_v2.txt`）、`aws-cli` の waiter ページ |
| サービス自身の docs の IAM ポリシー例（Markdown twin） | 初回取得 2026-12-01（`gen_iam.py` の `TWIN_DATE`）、追加取得 2026-12-14〜17・2026-12-23〜24。ページに書く取得日は `data/iam-twins/picks.tsv` の `retrieved` 列 | `iam-actions` ページの `Snippet taken from` |
| 手書きガイドの Markdown twin（docs.aws.amazon.com） | 取得 2026-12-02 + 各ガイドの Document history の日付（`data/guides/_doc_history.tsv`、`data/guides/sources.tsv`） | 手書きガイド |
| npm `aws-cdk-lib` 2.278.0 の jsii アセンブリ | tarball SHA-256 `a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec`（`decisions-guides.md`） | `aws-cdk` のモジュール README |
| `boto/boto3` 1.45.7 の `docs/source/guide/*.rst` | タグ 1.45.7（`data/guides/boto3/listing-1.45.7.tsv`） | `aws-sdk-python` |

### 再生成の流れ

1. 復元手順のあと、「除外したもの」を pin どおりに取り直す（`api-models-aws` の clone（削除されたモデルを戻すため履歴が要る）、botocore 1.45.8、SAR の `full.md` / `llms.txt` / JSON、IAM ポリシー例の twin、CLI リファレンス）
2. `PIN_ROOT="$(git rev-parse --show-toplevel)/skills" bash tools/gen_all.sh <api-models-aws> <botocore data dir> <空の out dir> [<topo skills file>]` で生成する（`PIN_ROOT` は main のページにある operation・型を同じページに置くための指定。未指定ではページ割りを固定せず全件を詰め直すため、追従の再生成では必ず指定する。waiter のページは `gen_cli_waiters.py ... --split-from <リポジトリのルート>` で固定する。4 番目の引数は shapes ページを型の依存順に割り付けるスキルの一覧。`gen_all.sh` の冒頭のコメント参照）。`gen_all.sh` は `data/removed_models.tsv` のモデルを足した `<out dir>.models` を作って生成し、そのページは main の内容に削除の 1 行を足したものにする
3. `bash tools/run_checks.sh <gen dir> <checks dir> <stub dir> <out dir>.models <base dir> <prev gen>` で検査する（`base` / `prev` は比較の基準。初回は main の `skills/` の写しを渡す）。markdownlint は別に実行する
4. `skills/aws-*` と差分を取り、変わったページを `unit_tree.py` で PR 単位に組み立てる（unit 一覧は `plan_units.py` で作り直す）

### `run_checks.sh` を通すまで

2026-12-23 に、まっさらな checkout でこの順に実行して確かめた。コマンドはリポジトリのルートで実行する。
`tools/` と `data/`・`topo-skills.txt`・`iam-no-example.txt` は同じ版でそろえる（生成器だけが新しいと、`gen_iam.py` が `noex.tsv` に無い prefix で止まる）。

1. 復元手順
2. `api-models-aws` の clone と checkout、`botocore` の wheel の展開（`botocore/data` を `_/tools/aws/data/botocore-1.45.8` へ置く）、上の `handlers.py` と 2 つの LICENSE 草案
3. `_/tools/aws/data/botocore_xform_cache.py.txt`: wheel の `botocore/__init__.py` から `sed -n '36,211p'` で写す
4. `_/tools/aws/lic/`（`make_license_draft.py` の入力）:

```bash
mkdir -p _/tools/aws/lic && cd _/tools/aws/lic
curl -sSL --fail -o aws__mit-0__master__MIT-0 https://raw.githubusercontent.com/aws/mit-0/master/MIT-0
curl -sSL --fail -o boto__botocore__1.45.8__NOTICE https://raw.githubusercontent.com/boto/botocore/1.45.8/NOTICE
curl -sSL --fail -o boto__boto3__1.45.7__NOTICE https://raw.githubusercontent.com/boto/boto3/1.45.7/NOTICE
curl -sSL --fail -o aws-cdk-lib.tgz https://registry.npmjs.org/aws-cdk-lib/-/aws-cdk-lib-2.278.0.tgz
tar -xzOf aws-cdk-lib.tgz package/NOTICE > aws-cdk-lib__2.278.0__NOTICE
cd -
```

5. 残りの取得物（`data/sar_full.md`・`data/sar_llms.txt`・`data/sar/`・`data/iam-twins/tw/`・`data/iam-twins/manifest.tsv`・`data/errata-src/`・`data/cli_v2_removals.py.txt`・`cli_ref_commands.tsv`）を置く（下の「除外したもの」）
6. 生成と検査（比較の基準は main の `skills/aws-*` の写し）:

```bash
A="$PWD/_/tools/aws"; W=$(mktemp -d)
mkdir -p "$W/base" && cp -Rp skills/aws-* "$W/base/"
PIN_ROOT="$PWD/skills" bash "$A/tools/gen_all.sh" <api-models-aws> "$A/data/botocore-1.45.8" "$W/out" "$A/topo-skills.txt"
bash "$A/tools/run_checks.sh" "$W/out" "$W/checks" "$W/stub" "$W/out.models" "$W/base" "$W/base"
cat "$W/checks/exits.txt"
```

`exits.txt` で 0 にならない行は次の 2 つだけが期待値（2026-12-21 の生成でも同じ）。それ以外が 0 でなければ失敗として扱う。

- `check_doc_tokens exit 1`: `check_doc_tokens.txt` の `LOST` が `macie2` の 1 件（`<para/>`）だけ
- `secret_gate stdin exit 1`: `secret_gate_stdin.txt` の要確認が 43 行（公式のモデルにある例示値・正規表現。増減したら中身を確かめる）

`aws-cli` の waiter ページ（`gen_cli_waiters.py`）とその fence の監査には、収録していない `data/guides/cli/`（CLI reference の twin `raw/`・`cli-measure.tsv`・`waiters-review.tsv`）が別に要る。無いと監査は該当の fence をすべて C にする。上の手順の `run_checks.sh` は waiter ページを生成しないので要らない。固定した waiter が上流から消えると生成は止まる（確かめたうえで `--allow-removed-waiters` を付ける）。

確認の範囲: 2〜4 は上のコマンドで取り直した。5 は作業時に保存した取得物を使った（取り直しは未検証）。Service Authorization Reference の `full.md` は同じ日の取り直しでも内容が変わったため、同じ生成物にはならない。取り直した場合は `SAR_DATE` を取得日に合わせ、件数の期待値も確かめ直す。

## 除外したもの

| 対象 | 除外理由 | 再取得・再生成 |
| --- | --- | --- |
| `data/models/`・`data/models-pinned/`（約 190 MB） | pin した `api-models-aws` の clone | `git clone https://github.com/aws/api-models-aws` → `git checkout 2db75858fb106a3570a7f936172e785c7b2f12c1`（履歴が要る。`--depth 1` は使わない） |
| `data/sar/`（約 18 MB、470 件）・`data/sar_full.md`（約 19 MB）・`data/sar_llms.txt`・`sar_root.json` | SAR の JSON・Markdown・索引の取得物 | `tools/fetch_list.py` / `tools/a_fetch_urls.py` で取り直す（`phase0-A.md`・`phase0-B.md` の実行記録）。新しい取得日になるため `gen_iam.py` / `gen_ops.py` の `SAR_DATE` を更新する。`data/not_published.tsv`（収録）は `sar_json_counts.py` で作り直す |
| `data/iam-twins/tw/`（約 24 MB）・`refetch-20261202/`・`manifest.tsv`（約 385 KB）・`fetch*.tsv`（`fetch-20261214.tsv`〜`fetch-20261217.tsv` の追加取得を含む）・`redirects-raw.tsv`・`bad1*` | IAM ポリシー例の twin の取得物と取得記録 | `iam_twins.py plan` → `fetch_twins.sh <fetch.tsv> <out dir> <manifest.tsv>` → `iam_twins.py links` → `iam_twins.py pick`（docstring 参照。並列 4 まで、429 は `--retry` で待つ）。選択結果の `picks.tsv`・`noex.tsv`・`plan.tsv`・`links.tsv`・`alias.tsv`・`flagged.tsv`・`redirects.tsv` と、`pick` の入力の判断表 `links-extra.tsv`・`exclude-fences.tsv`・`unpublished.tsv`・`successor.tsv`・`pinned.tsv`、`gen_iam.py` が読む `noex-text.tsv` は収録。追加取得の取得日は `fetch_twins.sh` に環境変数 `RETRIEVED` で渡す |
| `data/guides/`（約 190 MB。下の 4 表を除く。波 2・3 の `w2/<skill>/` を含む） | 手書きガイドの llms.txt・twin・TOC・整形結果・棚卸しの出力 | `guide_inventory.py <A>` → `guide_fetch.py fetch|dochist|clean <A>` → `guide_scope_v3.py` → `guide_units.py`（波 2・3 は `guide_w2.py`）。収録したのは `sources.tsv`・`_doc_history.tsv`・`_guides.tsv`・`boto3/listing-1.45.7.tsv` |
| `data/errata-src/`（約 1.9 MB） | errata・`data/iam_notes.tsv` の根拠として取得した docs ページ | `check_errata.py` と `gen_iam.py`（iam_notes の evidence の照合）が使う。`data/errata.tsv` と `data/iam_notes.tsv` の URL から取り直す |
| `data/botocore-1.45.8/`（約 24 MB） | PyPI の wheel `botocore-1.45.8-py3-none-any.whl` の `botocore/data` の写し（`gen_all.sh` の 2 番目の引数） | `pip download botocore==1.45.8 --no-deps` で取り直して展開する（wheel の sha256 は PyPI の digest と照合） |
| `data/gh/` | GitHub の PR 一覧・GraphQL 応答（GCP の先例の調査） | 不要（`gh api` で取り直せる） |
| `data/botocore_xform_cache.py.txt`・`data/cli_v2_removals.py.txt` | 上流ソースの写し（botocore 1.45.8 の `botocore/__init__.py` 36〜211 行、awscli の CLI v2 removals） | pin した版のソースから同じ範囲を写す（`gen_ops.py` はファイルが無いと特例・削除なしで動くため、再生成前に必ず置く） |
| `data/cli-code-examples/`・`data/managed-policy-ref/` | `guide_check_unit.py` が照合に使う docs ページの写し | docs から取り直す（`guide_check_unit.py` の docstring 参照） |
| `cli_ref_commands.tsv`（684 KB） | CLI v2 リファレンスの索引から作る大きな派生表（`gen_ops.py` が読む） | `cli_ref_list.py <html dir> cli_ref_commands.tsv`（CLI v2 リファレンス 461 名前空間の索引ページを取り直してから） |
| `LICENSE.draft.md`・`LICENSE.draft.aws-cdk.md`・`LICENSE.draft.aws-sdk-python.md`・`lic/` | `make_license_draft.py` の出力と、その入力のライセンス本文の取得物 | `lic/` に pin した各上流の LICENSE / NOTICE を取り直して `make_license_draft.py`（`--extra`）を実行する。`skills/aws-*/LICENSE.md` のスキル名を `{{SKILL}}` に戻しても作れる |
| `out/`・`gen-measure/`・`evidence-A/` | 生成物（`gen14`〜`gen85`・`cli-waiters-v*`）・検査結果・unit の一覧・実行記録 | `gen_all.sh` → `run_checks.sh`、`plan_units.py` / `cli_waiter_units_v3.py` |
| `trial-prep.md`・`trial-rounds.md` | 秘密情報ゲートが Secrets Manager の ARN の例（`secret` の後に `:` と ARN の残りが続く形）を鍵名の規則に当てる（誤検出）。保管の条件（ゲートのヒット 0 件）を満たさないため収録しない。gen85 の `secret_gate.py` で足した Secrets Manager の ARN の例外（2026-12-14）は形が厳密に合う ARN だけを除くため、2026-12-17 にこの版で検査しても 2 件とも要確認が 1 件ずつ残る | 試行 PR（2026-12-01〜03）の準備と経過のメモ。内容は `phase0-B.md`・`decisions-guides.md`・各ツールの docstring に要点がある |
| `agent-ids.md`・`brief-noreply.txt` | 作業セッションのサブエージェント ID と、作業者のアカウントに関わるメモ | 不要 |
| 計測・実行記録（`ratelimit-*.tsv`・`*-log.tsv`・`check_*_run.txt`・`estimate*.txt`・`fence-*.txt`・`lint-gen-all.txt`・`measure_*.tsv`・`iam_measure.tsv`・`doc_stats.txt`・`fullmd-head.tsv`・`guides-raw.tsv`・`note-parity.tsv`・`ai-*scan*.tsv`・`boundary-candidates.tsv`・`boundary-summary.txt`） | Phase 0 の取得記録・計測・走査の出力 | 各ツール（`estimate.py`・`a_*.py`・`fence_audit.py` ほか）を再実行する |
| `__pycache__/`、`tools/bak/`、`*.bak*`（`*.bak-<日付>-gen<N>`・`*.<日付>.bak`・`bak_excluded.tsv.*` を含む） | キャッシュ・作業中の退避 | 不要 |
| `tools/render_code_spans.py`・`tools/render_code_spans.js`・`tools/w2_tree.py`・`tools/w3_tree.py`・`tools/sim_wave3.sh` | 1 回きりの作業用スクリプト。`render_code_spans.*` は `out/gen71.diff-vs-gen70.txt` を決め打ちで読む gen71 の描画確認、`w2_tree.py` は波 2 パイロット aws-cognito の issue ツリーの描画、`w3_tree.py`・`sim_wave3.sh` は波 3 の issue ツリーの作成・試走 | 不要 |

## 既知の制約

- `tools/unit_tree.py` は既定で `out/`（`units-v11/`・`gen38/`・`cli-waiters-v12/`）の生成物と unit 一覧を前提にし（`--units` / `--gen` で別の一覧・生成物を渡せる）、`tools/plan_units.py` は `out/` の生成物を引数に取る。`out/` は保管していないため、再生成した生成物から unit 一覧を作り直してから使う
- `tools/run_checks.sh` の `base` / `prev` 引数は比較の基準になる過去の生成物（`out/base13-reference` など）を前提にする。保管していないため、初回は main の `skills/aws-*` の写しなどを基準に渡す
- `tools/secret_gate.py` をこのファイル自身に通すと、`NOT_SECRET_TOKEN = {...` の行（51 行目）が鍵名の規則に 1 件当たる（誤検出）。`tools/azure/` の同じ扱いで、利用者の判断で許容している
- 試行 PR のメモ `trial-prep.md`・`trial-rounds.md` は上記のとおり収録していない。`tools/gen_ops.py`・`tools/unit_tree.py`・`tools/fence_audit.py`・`tools/cli_ref_list.py`・`tools/make_trial_tree.py` と指示書（`brief-*.md`）にはこれらへの参照が残る
- `tools/secret_gate.py` は未定義のオプションを受けると stdin モードへ流れ、標準入力が空なら未検査のまま終了コード 0 になる。`--root` に複数のパスを渡しても最初のパスしか検査しない（docstring の「不正な引数は exit 2」と食い違う）
- `tools/fetch_twins.sh` は出力ディレクトリ `$out` を `bash -c` の文字列へ直接埋め込むため、`"`・`$`・`` ` `` を含むパスを渡すと子シェルで評価される。`curl` の URL の前に `--` が無い。manifest の取得日の列は環境変数 `RETRIEVED` で渡し、省略すると `2026-12-01` になる（再取得では必ず渡す）
- `tools/run_checks.sh` はスキル名の列挙に `$(ls ...)` の未クォート展開を使う（空白・グロブ文字を含む名前で分割される）
- `tools/guide_scope_v2.py` は `guide_cli_measure.py` の `role="subcommand-missing"` の行を除外せず、未取得の raw を `clean_twin.py` に渡して停止する
- `tools/check_errata.py` は `shape="*"` の行で文字どおりの `### *` 見出しを探すため、`--partial` では対象のシェイプがあっても E3 の検査を飛ばす
- `tools/guide_fetch.py` の保存名の衝突判定は今回の未取得 URL だけを見る。別の実行で取得済みの URL と大文字小文字の違い・180 文字の切り詰めで衝突すると、既存の本文を上書きする
- `tools/make_trial_trees_pr.py` は改行で終わる差分の末尾の空要素を不正な行とみなし、差分の最後のファイルが SKILL.md だと SystemExit で止まる
- `tools/simulate_units.py` は unit に載るページが生成物に無いとき黙って検査対象から外し、そのページへのリンクも解決済みと数える
- `tools/check_doc_tokens.py` は docstring では終了タグも集めるとするが `handle_endtag` が無く、終了タグだけが消えた生成物を検出しない
- `tools/fence_audit.py` は存在しないルートや Markdown の無いディレクトリを渡しても終了コード 0 で終わる
- `tools/md_ops.py` の `data/added_drop.tsv` の未使用行の検査は行のキー（モデル, prefix）のうちモデルしか見ないため、同じモデルに prefix の違う行が複数あると未使用の行を見逃す。`tools/gen_ops.py` の `added_drop_note()` は 1 ページに該当する行が複数あっても先頭の行の出典・引用しか書かない（gen85 の `added_drop.tsv` は 1 行だけなので出力には影響しない）
- `tools/guide_w2.py` の取得（`_fetch_many()`）は保存名の大文字小文字の衝突を避けるときに末尾 3 文字を拡張子とみなすため、`html` サブコマンドの `.html` の名前では拡張子が壊れる。`clean` のラベル照合（`_parity_html` / `_parity_md`）はページ名の語幹だけをキーにするため、1 スキルの複数ガイドに同名のページがあると上書きされる
- `tools/gen_ops.py` は operation ごとの追加権限の一覧で変数 `named` を上書きするため、`generate()` が返す型数（標準出力と計測 TSV の `shapes` 列）が最後の operation の追加権限数になる

## ファイル一覧

- ルートのメモ: `phase0-A.md` / `phase0-B.md`（Phase 0 の報告）、`decisions-guides.md`（手書きガイドのユーザー決定）、`per_skill.md`（スキルごとの見積もり）、
  `brief-phase0-A.md` / `brief-phase0-B.md` / `brief-phase0-common.md` / `brief-trial-prep.md` / `brief-gen-fix.md` / `brief-guides.md`（サブエージェントへの指示書）
- ルートの判断データ・割り当て表: `assign.tsv`（モデル・IAM prefix → スキル）、`services.tsv`（452 サービスの表）、`iam_prefix.tsv`、`boundary.tsv`、`a-case-override.tsv`、`guides.tsv`（ガイド一覧）、
  `iam-no-example.txt`（ポリシー例の無い prefix。`data/iam-twins/noex.tsv` に合わせた版。`check_skills.py` が `picks.tsv`・`noex.tsv` との食い違いを検出する）、`cli_commands_v2.txt`（CLI v2 の名前空間）、`cli_compare.tsv`
- `data/`: `errata.tsv`（モデル・docs の誤りの訂正）、`iam_notes.tsv`（`iam-actions` ページの Notes に足す行と根拠）、`example_fixes.tsv`、`review_notes.tsv`（レビューで足した Notes）、`not_published.tsv`（SAR JSON にだけあるものの件数）、
  `model_alias.tsv`（同じ API を別モデルが提供する対応）、`model_notes.tsv`（モデル単位の Notes の行と根拠）、`added_drop.tsv`（足さなかった同名 action と根拠）、
  `refine_drop.tsv`・`refine_explicit.tsv`（SAR の節の action の除外・衝突扱いしない明示）、`sar_fixes.tsv`（Service Authorization Reference の表の誤りの訂正）、`removed_models.tsv`（上流が削除したモデル）
- `data/iam-twins/`: `picks.tsv`・`noex.tsv`・`plan.tsv`・`links.tsv`・`alias.tsv`・`flagged.tsv`・`redirects.tsv`・`links-extra.tsv`・`exclude-fences.tsv`・`unpublished.tsv`・`successor.tsv`・`pinned.tsv`・`noex-text.tsv`
- `data/guides/`: `sources.tsv`・`_doc_history.tsv`・`_guides.tsv`・`boto3/listing-1.45.7.tsv`
- `tools/` の機械生成: `gen_all.sh`、`gen_ops.py`、`gen_iam.py`、`gen_index.py`、`overview.py`、`gen_cli_waiters.py`、`make_license_draft.py`、`md_ops.py`、`sar_md.py`、`service_map.py`、`models.py`、`doc_tags.py`、`op_links.py`、`retain_removed.py`
- `tools/` の検査: `run_checks.sh`、`check_skills.py`、`check_operations.py`、`check_assign.py`、`check_op_actions.py`、`check_doc_tokens.py`、`check_errata.py`、`check_json_leak.py`、`fence_audit.py`、`verify_twin_snippets.py`、`sum_np_notes.py`、`compare_op_actions.py`、`compare_three.py`、`xcheck_refined_iam.py`、`secret_gate.py`、`secret_gate_selftest.py`、`pin_pages_selftest.py`、`make_stub_skills.py`、`preaudit.py`、`preaudit_triage.py`、`scan_*.py`、`show_fences.py`、`pr_blob_compare.py`
- `tools/` の取得と前処理: `fetch_list.py`、`a_fetch_urls.py`、`fetch_twins.sh`、`refetch_unreachable.sh`、`refetch_summary.py`、`resolve_html.sh`、`clean_twin.py`、`grep_twin.py`、`iam_twins.py`、`iam_prefix.py`、`sar_json_counts.py`、`cli_all.py`、`cli_ref_list.py`、`cli_spot.py`、`enum_nonmodel.py`、`parse_root_llms.py`、`access_check.py`、`xform_check.py`、`a_*.py`
- `tools/` の手書きガイド: `guide_inventory.py`、`guide_w2.py`、`guide_fetch.py`、`guide_scope_v2.py`、`guide_scope_v3.py`、`guide_units.py`、`guide_check_unit.py`、`guide_check_unit_table_selftest.py`、`guide_cdk_enum.py`、`guide_cli_measure.py`、`verify_row_split.py`、`table_probe.py`、`cfn_1758_verify.py`
- `tools/` の PR 単位（unit）と見積もり: `plan_units.py`、`simulate_units.py`、`unit_tree.py`、`cli_waiter_units_v2.py`、`cli_waiter_units_v3.py`、`make_trial_tree.py`、`make_trial_trees_234.py`、`make_trial_trees_pr.py`、`estimate.py`、`doc_stats.py`、`measure_*.py`、`op_iam_coverage.py`、`policy_example_probe.py`

## 関連

- `tools/azure/README.md`（同じ方式の先例）
- `AGENTS.md`（`aws-*` の機械生成ページの fence の例外）
