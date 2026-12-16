# エージェント呼び出し数の予算

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

Workflow ランタイムは 1 ランあたりのエージェント数に上限を持つ。上限に達したランは `completed` として返るため、
予算を持たないスクリプトは PR 作成直後の未監視のまま終わる（Issue #592）。本書は上限値の根拠、数え方、
新規着手を止める式、止めたあとに返す情報をまとめる。実装は `dev/implement-issue-tree/scripts/implement-issue-tree.src.js` の
`agentBudget` 宣言部（定数・`agentBudgetHold`）と駆動部冒頭の `wrapAgentCounting` による差し替え。

本書は索引。本文は主題別のファイルに分けた。**全文を読まない**。下の表で必要な節のファイルを引き、そのファイルだけを開く（見出しは `grep -n '^#'` で探す）。ファイル内の「上の」「下の」「前述」などの位置を示す語は、同じファイル内の位置を指す。別のファイルの節を指すときは、ファイル名と節名で書いてある。

| 読む場面・主題 | ファイル | 節名・項目 |
|---|---|---|
| 上限値 1,000 の根拠・予算枯渇による停滞・ゲートの評価と予算保留・終了時の note の停止理由 | [agent-call-budget/limit-and-exhaustion.md](agent-call-budget/limit-and-exhaustion.md) | 「上限値 1,000 の根拠」、「予算枯渇による停滞」、「ゲートの評価と予算保留（monitoring 再開）」、「終了時の note の停止理由（…）」 |
| 数え方・新規着手を止める式（1 issue の目安・base 側の失敗のゲートの再観測・監視の待機・終了処理の予備）・止めたあとに返す情報・検証していない点 | [agent-call-budget/counting-and-stop.md](agent-call-budget/counting-and-stop.md) | 「数え方（…）」、「新規着手を止める式」（「前進保証」・「1 issue の目安 30 の内訳」・「base 側の失敗のゲートの再観測」・「監視の待機」・「終了処理の予備」）、「止めたあとに返す情報」、「検証していない点」 |
