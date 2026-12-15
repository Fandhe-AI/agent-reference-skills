---
description: context（トークン）を増やさない予算規約。SKILL.md・補助ファイル・references・CLAUDE.md・rules・agents のサイズ上限と作業習慣。
---

# context 予算規約

スキル起動・新規セッションのたびに SKILL.md・CLAUDE.md・`paths:` 無しの rules が全文 context へ入る。増やさない。根拠・実測・例外の候補は `../../docs/context-budget.md`。KB は 1,000 バイト（`wc -c`）で数える（`./skill-anatomy.md` と同じ）。

| 対象 | 予算 |
|------|------|
| SKILL.md | 上限 30 KB・目標 20 KB・500 行以下。超えるときは `./skill-anatomy.md`「補助ファイル」節に従い探索ガイドを分ける |
| 補助ファイル（`layout.md`・`task-map.md`・`coverage.md`・`freshness.md`） | 1 ファイル 30 KB 以内。超えるなら主題で分ける |
| references の 1 ページ | 目安 30 KB。超える場合の扱いは下の「references の超過」 |
| CLAUDE.md | 20 KB 以下 |
| `paths:` 無しの rules | 1 本 5 KB 以下・合計 30 KB 以下。特定パスの作業でしか要らない rule には `paths:` を付ける |
| `.claude/agents/**/*.md` | 1 本 5 KB 以下。frontmatter の `name`・`model`・`tools` は予算のために変えない |

## 書き方

- SKILL.md は索引（目的・探索手順・タスク→カテゴリ表・使い分け）に徹し、本体は `references/` に置く。`references/` は原典の言語のまま（`./reference-template.md`）。補助ファイルは `references/` に置かない。
- 経緯・Issue/PR 番号つきの理由・実測記録・長い判定表は、CLAUDE.md・rules・agents に書かず `docs/` へ置く（経緯はコミット・PR 本文）。rules の詳細は `docs/rules/<rule 名>/` へ移して 1 行で指す。
- 移設先も節ごとにファイルを分ける（巨大な移設先は元と同じ問題を再生産する）。

## references の超過

機械生成ページ（`aws-*` の `references/api/`・`iam-actions/`、`gcp-*` の `references/rest/`・`rest-schemas/`・`gcloud/`・`iam/`）は手で分割しない（再生成で戻る）。それ以外の原典ページ（蒸留・転記）も、原典との対応を壊す分割はしない。どれを予算の例外とするかは**未決定**（ユーザー判断待ち）。候補・現状の本数・内訳は `../../docs/context-budget.md`。決まるまでは、既存の超過ページを予算のために分割しない。手書きの reference を新たに 30 KB 超にするときは PR 本文に理由を書く。

## 作業習慣

- 巨大ファイルは全文 Read せず `grep -n '^#'` で見出しを出し、`offset`/`limit` で必要な節だけ読む。同じファイルを繰り返し読まない。
- 調査は subagent に委譲し、報告は要点のみ（ログ全文を貼らない）。検証では出力全体と終了コードを確認する（大きい出力はファイルに受ける）。絞るのは呼び出し元への報告だけ。

## 守り方

新しい CI チェックは追加しない。規約と PR レビューで守る。既存の超過は、そのファイルを触る PR で予算内へ寄せる。
