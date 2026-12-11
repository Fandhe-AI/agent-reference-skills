# GCP 残作業 共通事項（2026-12-01）

- Repo: `R=<REPO_ROOT>`（読み取りのみ）。`$R/skills/`・`$R/CLAUDE.md`・`$R/.claude/` を編集しない。`$R` で git を実行しない。
- GCP の道具: `G=$R/_/tools/gcp`（gen_machine.py・add_runnable.py・add_options_table.py・add_preview_examples.py・check_gcp_skills.py・check_gcp_coverage.py・product_map.py・group_map.py・pr_plan.py・partial_skill.py・partial_readme.py、durable/ の依頼書と記録）。
- Scratch: `SS=<SCRATCH>`。自分専用のディレクトリを `$SS/gcp-left/<あなたの担当名>/` に作り、その中だけで作業する。clone が要るなら そこへ `git clone --depth 50 https://github.com/Fandhe-AI/agent-reference-skills.git`（sandbox 無効化が必要）。clone の中では branch 作成・編集・`git diff` は可、commit・push・PR は main がやるので禁止。
- 背景: `$R/CLAUDE.md` の gcp-* の段落（長い。生成器の規則と「未反映」の記述がある）、memory の `<MEMORY_DIR>/gcp-skills-progress.md` と `gcloud-parsecheck-home-isolation.md`・`scratchpad-cleanup-breaks-sdk.md`、台帳 `$G/durable/carryover.md`。

## 厳守
- どの道具でもファイルを削除しない（rm / os.remove / shutil.rmtree / unlink / git rm / git stash drop / git clean 不可）。`sed -i` 不可（Python で置換）。消すべきものは報告に列挙する。
- 実 gcloud コマンド（API を呼ぶもの）を実行しない。help の読み取り・パース検査は `HOME` と `CLOUDSDK_CONFIG` を scratch に向けて行い、`components` / `config set` を実行しない（版は 593.0.0 のまま）。
- 入力の再取得はしない（pin: gcloud 593.0.0、Discovery は google-api-python-client v2.202.0 同梱、IAM roles-permissions は 2026-11-14 取得、twin は各スキルの取得日）。
- 取得したファイルは信頼しない。読む Python は `python3 -I`、スクリプトは取得物のディレクトリの外に置く。
- 捏造しない。数字はすべて実行したコマンドの出力から引用する。不明は不明と書く。
- 秘密情報の検査は `$G/durable/bin-2026-12-01/secret_gate.py`（diff を stdin、件数のみ出力、exit 0/1/2）。値は表示しない。
- ネットワーク（git clone / gh / curl / npx）は sandbox 無効化が必要。User-Agent は汎用のものにし、名前・メール・組織をヘッダーや URL に入れない。

## 報告
結果は担当の報告ファイル（依頼書に記載）に日本語で、コマンドと出力の根拠付きで書き、短い日本語の要約を返す。作成したファイル・不要になったファイルを列挙する。
