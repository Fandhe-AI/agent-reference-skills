# 並列投入の概要・Codex での実行・モデル割り当て・よくある失敗の 1 行

`skill-details.md` から引く主題別ファイル。SKILL.md から逐語で移した。markdown リンクの相対先を `references/` 基準へ機械的に書き換え、「下の」「上の」などの位置表現を `SKILL.md「<節名>」` の参照に替えた。

## 並列投入の概要（SKILL.md 冒頭から移動）

末端の実装イシューは post-order DFS の順序を優先度として空きスロットへ貪欲投入し、最大 `parallel`（既定 3）件まで並列実行する。各 implement / fix は独立した git worktree で隔離実行される。待機条件は機能的依存（`dependsOn`）と親子関係（親は全子の完了を待つ verify-close）だけ。

## Codex で実行する

Codex には Workflow ランタイムが無いため、同梱のランナー `runner/run.mjs` が同じ生成物を Node で評価し、`agent()` を `codex exec` のエージェントで動かす。ホストの判断は Workflow 版と同じで、SKILL.md「フロー」と SKILL.md「引数」の意味もそのまま使える。起動は対象リポジトリのメイン worktree で `node <skillDir>/runner/run.mjs --tool codex --args <args.json>`（まず `--dry-run`）。前提・終了コード・autoMerge の前提・ガードの限界・ログの片づけは [references/runners.md](runners.md)、内部の詳細は [runner/README.md](../runner/README.md) を参照する。OpenCode は未対応（`--tool opencode` は終了コード 3）。

## モデル / effort 割り当て（SKILL.md の表）

| エージェント | model | effort |
|------------|-------|--------|
| `recover:#N`・`plan:#N`（計画判断） | セッション継承 | medium（recover）/ high（plan） |
| `impl:#N`・`review:#N`・`fix:#N`・`merge:#N`（監視）・`close:#N` | sonnet | medium |
| `plan:issue-tree`（Tree 取得・依存抽出）・`pr-bind:#N` | sonnet | medium（plan:issue-tree）/ low（pr-bind） |
| `plan:declared-deps-*`・`plan:out-of-tree-deps-*`・`plan:root-ancestors-<round>`・`plan:skip-labels`・`notify-blocked`・`detect:external-checks`・`state:*`・`nonce:seed` | haiku（`state:*` は未返却時 sonnet へ 1 回フォールバック） | low |
| `merge:added-files:#N`・`optin-record-verify:#N`・`merge:fix-overlap:#N`・`merge:failed-checks:#N`・`base-red:recheck:#N`・`merge:policy-paths:#N`（観測の封筒の転記） | haiku（転記ミス・例外・取得失敗のときだけ sonnet で 1 回取り直す） | low |
| `plan:human-result:#N`（`-retry`。前提の人の作業の結果の機械取得） | haiku（再試行は sonnet） | low |
| `optin-record-reverify:#N`（2 回目の独立観測） | sonnet（失敗のとき sonnet で 1 回取り直す） | low |

機械的な agent は封筒の転記だけで判断を持たない（判定はホストの決定的コード）。行ごとの根拠・起動条件は skill-details.md「モデル / effort 割り当て（全文）」。

## よくある失敗（SKILL.md から移した行）

同じ内容は SKILL.md「Step 6: CI / 外部チェック監視・レビューコメント解決確認・squash merge する（Merge）」の「全チェックが pass に見えるのにマージが進まない場合」の段落にある。禁止・承認・停止・セキュリティに関わる行は SKILL.md の表に残している。

| 問題 | 回避策 |
|------|--------|
| 全チェックが pass に見えるので CI 起因を除外し、PR の差分を疑い続ける | 同名 check-run の重複件数を実測する（Step 6 の該当分岐）。cancel された run の残存 check が BLOCKED の原因になり得る |
