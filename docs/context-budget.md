# context 予算の根拠と現状

`.claude/rules/context-budget.md`（常時ロードされる要点）の詳細。守る手段は規約と PR レビューで、CI チェックは足さない。KB は 1,000 バイト（`wc -c`）で数える。

## なぜ予算が要るか

スキルを起動すると SKILL.md が、セッションを始めると CLAUDE.md・`paths:` の無い rules が全文 context へ入る。委譲のたびに agent の本文も入る。読まれる量は書いた量に比例し、手順に不要な経緯・実測記録・判定表は毎回の token になる。

一度増えた常時ロードは毎回のセッションで払い続けることになるため、増やさない。

パスに紐づかない行動規範（コミット・セキュリティ・委譲・検証など）に `paths:` を付けない理由: 必要な場面で読まれなくなる。

## 予算の一覧

| 対象 | 予算 | 2026-12-16 の実測 |
|------|------|------------------|
| SKILL.md（218 本） | 上限 30 KB・目標 20 KB・500 行以下 | 最大 29,949 B（`gcp-networking`）・30 KB 超 0 本・20 KB 超 28 本・500 行超 0 本 |
| 補助ファイル（`layout.md`・`task-map.md`・`coverage.md`・`freshness.md`） | 1 ファイル 30 KB 以内 | 最大 17,135 B（`aws-iam/task-map.md`） |
| CLAUDE.md | 20 KB 以下 | 導入前 20,394 B → 導入後 19,804 B |
| `paths:` 無しの rules | 1 本 5 KB 以下・合計 30 KB 以下 | 点検前は 7 本・27,018 B で、5 KB 超は `security.md`（9,699 B）だけ。点検後は本規約を含む 8 本・25,403 B で、最大は `security.md` の 4,971 B |
| `.claude/agents/**/*.md`（11 本） | 1 本 5 KB 以下 | 点検前は 6 本が 5 KB 超（最大 8,374 B）。点検後は 11 本とも 5 KB 以下（最大 `reference-updater.md` の 4,996 B・次が `reference-researcher.md` の 4,949 B）。この 2 本は報告書式・コード例を省ける対象の一覧・エラーハンドリングを `docs/agents/` へ原文のまま移し、本文に Read する時機を書いた（禁止・責務・判定基準・完了条件は本文に残した） |
| references の 1 ページ | 公式ドキュメントを写したもの・機械生成は対象外。新しく書く・全面的に書き直すものは 30 KB 以内を目標。手書きは既存の超過ページも更新するときに 30 KB 以下へ分ける | 下の「references の現状」 |

MEMORY.md はこのリポジトリに無いため対象外。`security.md` の詳細は `docs/rules/security/`（`owasp-table`・`secret-detection`・`command-injection-examples`・`ssrf-denylist`）へ原文のまま移した。

## 何をどこへ書くか

| 内容 | 置き場所 |
|------|----------|
| 探索手順・タスク→カテゴリ表・使い分け | SKILL.md（30 KB 超は補助ファイル。`.claude/rules/skill-anatomy.md`「補助ファイル」節） |
| 原典から蒸留・転記したページ | `references/<category>/<page>.md`（原典の言語） |
| 規約の詳細・長い例・実測記録 | `docs/`（rules の詳細は `docs/rules/<rule 名>/`、スキル個別の規約は `docs/skill-conventions/`） |
| 経緯・Issue/PR 番号つきの理由 | コミット・PR 本文 |

## references の現状（2026-12-16 測定）

`git ls-files 'skills/*/references/**'` の 33,724 ファイル（`reference/` は無い）を `wc -c` で測った。30,000 B 超は **1,782 本**（75 スキル。全体の 5.3%）で、合計 128,883,917 B。

| 区分 | 本数 |
|------|------|
| 30〜60 KB | 918 |
| 60〜100 KB | 498 |
| 100 KB 超 | 366 |
| `aws-*` 内 | 642 |
| `gcp-*` 内 | 1,098 |
| その他 | 42（`hermes-agent` 5・`tailwindcss` 4・`anthropic-claude-code` 4・`fandhe-db` 3・`electron` 3 ほか） |

上位 10（いずれも docs が機械生成と書くディレクトリ `references/api/`・`rest/`・`rest-schemas/`）:

| B | パス |
|---|------|
| 287,142 | `skills/aws-s3/references/api/s3/operations-1.md` |
| 271,434 | `skills/aws-security/references/api/kms/operations-1.md` |
| 268,019 | `skills/aws-s3/references/api/s3/operations-3.md` |
| 258,641 | `skills/gcp-compute/references/rest-schemas/compute/compute-3.md` |
| 258,297 | `skills/gcp-compute/references/rest/compute/compute-3.md` |
| 250,806 | `skills/gcp-compute/references/rest-schemas/compute/compute-2.md` |
| 246,456 | `skills/gcp-compute/references/rest/compute/compute-6.md` |
| 245,336 | `skills/gcp-agent-search/references/rest/discoveryengine/discoveryengine-3.md` |
| 243,338 | `skills/aws-s3/references/api/s3/operations-2.md` |
| 242,222 | `skills/gcp-compute/references/rest-schemas/compute/compute-5.md` |

### 例外（決定）

公式ドキュメントを写した references（reference-updater などで生成・更新するもの）は、1 ファイル 30 KB の上限の対象外とする。索引（README・task-map 等）から引いて必要な節だけ読む前提のファイルで、分割しても次の更新で再生成されるため。読むときは全文を読まず、`grep -n '^#'` と `offset`/`limit` で該当節だけ読む。新しく書く・全面的に書き直す references は 30 KB 以内を目標にする。既存の超過ページは予算のために分割しない。reference-updater には、1 ファイルが 30 KB を超えるときは見出しで探せる構成にし、分割が要ると判断したら自分では分割せず更新レポートの推奨アクションに書く旨を書いた（機械生成ページと既存の超過ページは対象外）。この括弧書きで対象外になるのは reference-updater が分割することだけで、ページを分割する方針の対象外ではない。

手書きの references の超過ページは、そのページを更新する PR で 30 KB 以下に分ける（方針）。ただし、更新するのが reference-updater のときは、その PR では分けず、次の手順で別の PR に回す。

- reference-updater は自分では分割しない。超過を更新レポートの推奨アクションに書いて引き継ぐ。
- 分割は、その引き継ぎを受けた別の PR で行う。行うのは人か、著作の agent。

上の「既存の超過ページは予算のために分割しない」は、公式ドキュメントを写したページと機械生成ページに当てはめる。機械生成か手書きか決まっていないページ（下の表の「上の生成区分以外のページ」）は、分ける前に確かめる。どのページでも、原典との対応を壊す分割はしない。

30 KB 超の 1,782 本の内訳（参考）:

| 区分 | 根拠 | 30 KB 超の本数 |
|------|------|---------------|
| 機械生成ページ（`aws-*` の `references/api/`・`iam-actions/`、`gcp-*` の `references/rest/`・`rest-schemas/`・`gcloud/`・`iam/`） | `docs/skill-conventions/aws.md`・`gcp.md`・`AGENTS.md` が生成器（`gen_ops.py`・`gen_iam.py`・`gen_machine.py`）による生成と書いている。手で分割すると再生成で戻る | 1,421（`gcp-*` の `gcloud` 472・`rest-schemas` 245・`rest` 157・`iam` 135、`aws-*` の `api` 392・`iam-actions` 20） |
| 上の生成区分以外のページ（蒸留か逐語転記かは未確認） | 公式ドキュメントを写したものは例外。手書きの新規ページは 30 KB 以内を目標にし、手書きの超過ページは上の方針と手順で分ける | 361 |

本数はスキルのファミリー（`aws-*`・`gcp-*`）と `references/` 直下のディレクトリ名の組で分けた。ディレクトリ単位の区分で、各ページが生成器の出力かどうかは 1 件ずつ突き合わせていない。

## 作業時の習慣

- 巨大ファイルは全文 Read せず、`grep -n '^#' <file>` で見出しを出し、`offset`/`limit` で必要な節だけ読む。ただし、監査・差分レビュー・規約や移動の検証など、全文を確かめないと正否を判断できない作業では全文を読む。
- 同じファイルを繰り返し読まない。必要な箇所は 1 回で読み切り、要点を計画に写す。
- 調査は subagent に委譲し、要約だけ受け取る。報告にログ全文を貼らない。
- 大きい出力（テストログ・`gh`・`git log` など）は、`mktemp` で作ったリポジトリの外の一時ファイルに受ける。終了コード・件数・失敗と警告の箇所は必ず確認する。使い終えたら、自分が作ったファイルだけを `rm` で消す（`rm -rf` は使わない）。絞るのは呼び出し元への報告だけで、検証では出力全体を確かめる。
- 移設先を作るときは節ごとにファイルを分ける（巨大な移設先は元と同じ問題を再生産する）。

## 測り方

```bash
# SKILL.md・補助ファイル
wc -c skills/*/SKILL.md skills/*/{layout,task-map,coverage,freshness}.md 2>/dev/null | sort -rn | head
# references の 30 KB 超（本数）
git ls-files 'skills/*/references/**' | tr '\n' '\0' | xargs -0 wc -c | grep -v ' total$' | awk '$1>30000' | wc -l
# CLAUDE.md・rules・agents
wc -c CLAUDE.md .claude/rules/*.md .claude/agents/*/*.md
```
