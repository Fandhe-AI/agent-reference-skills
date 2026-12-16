---
description: context（トークン）を増やさない予算規約。SKILL.md・補助ファイル・references・CLAUDE.md・rules・agents のサイズ上限と作業習慣。
---

# context 予算規約

スキル起動・新規セッションのたびに SKILL.md・CLAUDE.md・`paths:` 無しの rules が全文 context へ入る。**context の消費は常に最小にする。** 一度増えた常時ロードは毎回のセッションで払い続けることになるため、増やさない。根拠・実測・例外の内訳は `../../docs/context-budget.md`。KB は 1,000 バイト（`wc -c`）で数える（`./skill-anatomy.md` と同じ）。

## 原則

- **常時ロードを純増させない。** CLAUDE.md・`paths:` の無い rules・agents に書き足す前に、`paths:` 付きの rule、`docs/` の主題別ファイル、コミットや PR 本文で足りないかを考える。足すなら、同じ量を削るか移す。
- **`paths:` は特定のパスの作業でしか要らない rule にだけ付ける。** コミット・セキュリティ・委譲・検証など、パスに紐づかない行動規範には付けない（必要な場面で読まれなくなる）。
- **要約で縮めない。** 禁止事項・判定基準・停止条件・完了条件は削らない。減らすときは、原文のまま移動させる。
- **常時ロードを増減させる PR では、本文に増減のバイト数を書く。**

## 予算

| 対象 | 予算 |
|------|------|
| SKILL.md | 上限 30 KB・目標 20 KB・500 行以下。超えるときは `./skill-anatomy.md`「補助ファイル」節に従い探索ガイドを分ける |
| 補助ファイル（`layout.md`・`task-map.md`・`coverage.md`・`freshness.md`） | 1 ファイル 30 KB 以内。超えるなら主題で分ける |
| references の 1 ページ | 公式ドキュメントを写したものは対象外（下の「references の例外」）。新しく書く・全面的に書き直すものは 30 KB 以内を目標 |
| CLAUDE.md | 20 KB 以下 |
| `paths:` 無しの rules | 1 本 5 KB 以下・合計 30 KB 以下。特定パスの作業でしか要らない rule には `paths:` を付ける |
| `.claude/agents/**/*.md` | 1 本 5 KB 以下。frontmatter の `name`・`model`・`tools` は予算のために変えない |

## 書き方

- SKILL.md は索引（目的・探索手順・タスク→カテゴリ表・使い分け）に徹し、本体は `references/` に置く。`references/` は原典の言語のまま（`./reference-template.md`）。補助ファイルは `references/` に置かない。
- 経緯・Issue/PR 番号つきの理由・実測記録・長い判定表は、CLAUDE.md・rules・agents に書かず `docs/` へ置く（経緯はコミット・PR 本文）。rules の詳細は `docs/rules/<rule 名>/` へ移して 1 行で指す。
- 移設先も節ごとにファイルを分ける（巨大な移設先は元と同じ問題を再生産する）。

## references の例外

公式ドキュメントを写した references（reference-updater などで生成・更新するもの）は、1 ファイル 30 KB の上限の**対象外**とする。索引（README・task-map 等）から引いて必要な節だけ読む前提のファイルで、分割しても次の更新で再生成されるため。読むときは全文を読まず、`grep -n '^#'` と `offset`/`limit` で該当節だけ読む。新しく書く・全面的に書き直す references は 30 KB 以内を目標にする。対象の本数・内訳は `../../docs/context-budget.md`。

## 作業習慣

- 巨大ファイルは全文 Read せず `grep -n '^#'` で見出しを出し、`offset`/`limit` で必要な節だけ読む。同じファイルを繰り返し読まない。
- 調査は subagent に委譲し、報告は要点のみ（ログ全文を貼らない）。
- 大きい出力は、`mktemp` で作ったリポジトリの外の一時ファイルに受ける。終了コード・件数・失敗と警告の箇所は必ず確認する。使い終えたら、自分が作ったファイルだけを `rm` で消す（`rm -rf` は使わない）。絞るのは呼び出し元への報告だけで、検証では出力全体を確かめる。

## 守り方

新しい CI チェックは追加しない。規約と PR レビューで守る。既存の超過は、そのファイルを触る PR で予算内へ寄せる。
