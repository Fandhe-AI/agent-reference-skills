# API 残量ゲートと使用回数

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

並行ランは同じトークンの GitHub API 上限を分け合う。残量を見て新規着手を控え、ランが使った回数（推定）を返す仕組み（Issue #1022）と、並行ラン数の見積り方をまとめる。実装は `dev/implement-issue-tree/scripts/implement-issue-tree.src.js` の `rateGate`・`rateRead`・`measureApiRate`・`rateGatePlan` 等、測定は `scripts/measure-rate-limit.sh`。

## 上限は並行ランで分け合う

- REST（core）は認証主体ごとに 1 時間 5,000 回（enterprise は上限が違う）。GraphQL は別枠で、`gh pr` / `gh issue` / `gh project` 系や Projects が使う。
- 同じトークンで動くすべてのラン・人手の `gh` 操作・CI がこの枠を共有する。N 並行ランは 1 ランの N 倍の速さで枠を消費する。
- 枠を使い切ると、取得の失敗でランが止まったり、着手 0 のまま多数のエージェントが動いたりする。

## 何を見て何を控えるか

| 項目 | 内容 |
|------|------|
| 読み取り | `gh api rate_limit`（core 枠を消費しない）を `measure-rate-limit.sh` 経由で読む。ラン開始時の基準標本・新規着手と monitoring 再開の前（dispatch の周回ごとに 1 回まで）・ラン終了時 |
| 下限 | `rateLimitCoreMin`・`rateLimitGraphqlMin`（既定 500）。残量がこれを割った軸があれば新規着手・monitoring 再開を保留する。0 でその軸のゲートを無効にする（残量の記録は続ける） |
| 実行中ノード | 実行中のノードがある間は待たずに保留し、完了を優先する。完了ごとに再評価する |
| 待ち | 実行中が 0 のとき、復帰まで（復帰待ち秒 + 5 秒・下限 30 秒）待って読み直す。1 ランで合計 `rateLimitMaxWaitSeconds`（既定 3600 秒）・8 回まで |
| 停止 | 待ちの上限を超える・タイマーが無い環境では、新規着手を止めて返却値 `apiRate.stopped` と未着手の note に理由・残量・下限・再開可能時刻（復帰時刻）を出す。実行中のノードは完了まで進む |
| 測定失敗 | fail-open（着手を止めない）。残量の読み取り失敗は残量不足の証拠ではなく、このゲートは API 浪費の抑制でありディスク枯渇のような破壊的資源の保護ではないため。連続 2 回失敗したらこのランの測定を止める。`apiRate.waits.readFailures` に残る |
| 再試行との関係 | 待ちは他の失敗の再試行の回数（`monitorsLeft`・`fixCount`・連続失敗・`agentRetryOnce`・依存宣言の attempt）に数えない |

## 返却値 `apiRate` の読み方

`usage` は `rate_limit` の `used` の差分による**推定**（`estimated: true`）。トークンを共有する他のランや人手の消費も含むため上界になる。窓（1 時間）が切り替わると、古い窓の末尾の消費が不明なので `lowerBound: true`（下限値）になる。残量の測定自体は枠を消費しない。測定に一度も成功しなければ `observed: false`。

| 欄 | 意味 |
|----|------|
| `enabled` | 少なくとも 1 軸のゲートが有効 |
| `thresholds` | `coreMin`・`graphqlMin`・`maxWaitSeconds` |
| `usage.core` / `usage.graphql` | `used`（推定回数）・`windowRolls`（窓の切替回数）・`lowerBound` |
| `usage.reads` | 測定に成功した回数 |
| `waits` | `count`・`seconds`（上限による待ちの回数・要求した待機秒の合計）・`readFailures`・`depsCount`・`depsSeconds`（依存宣言の抽出が待った分。参考値で、`count`・`seconds` とは別に数える） |
| `last` | 最後の標本の `remaining`・`limit`・`resetAt` |
| `stopped` | 待てずに止めたときの `reason`（`no-timer` / `wait-count` / `wait-budget`）・`resource`・`remaining`・`min`・`resetAt`・`waitSeconds`・`waitedSeconds`・`maxWaitSeconds`。止めていなければ `null` |

## 並行ラン数の見積り

1. 単独で 1 ランを流し、`usage.core.used`（窓切替がなければそのまま。`lowerBound` なら別のランの標本を足して見る）と、メインセッションが測る経過時間 T（時間）から、1 ランの消費率 r = used ÷ T（回/時）を求める。
2. 余裕率 m（例 0.7）を掛けて、並行ラン数 N ≲ floor(m × 5000 ÷ r) とする。GraphQL も同様に見積もり、小さい方を採る。
3. 例: r = 1,200 回/時なら 5000 × 0.7 ÷ 1200 ≒ 2.9 なので 2 並行。
4. `waits.count` や `stopped` が出たら見積りが楽観的だった目印で、N を下げる。`rateLimitCoreMin` は他のランが使い切る前に控えるための余白で、並行数が多いほど大きくする。

## 制約と非目標

- 待ちの再評価は実行中ノードの完了ごと・全体が止まった後にしか行わない（長い monitor の最中は再評価が遅れる）。タイマーによる定期再評価は今回の範囲外。
- `waits.seconds` は要求した待機秒の合計で、実測の壁時計ではない。
- `dryRun: true` では測定しない（`apiRate.observed` は `false`）。
- 各エージェント内の `gh` 呼び出しの個別のレート制限は、既存の再試行・分類（`pr-push` の `rate-limited` など）に任せる。このゲートは新規着手・再開の頭でだけ働く。
- 封筒つきの測定値は転記ミスの検出であり、マージ・push・削除の可否には使わない（`script-trust-model.md`）。
- ゲートの測定と待機後の再測定は agent 呼び出しを使う。最初の着手でも通過後に予算を再判定し、待機前の測定分は免除、待機後の再測定分は数える（Issue #1027。`agent-call-budget.md` の前進保証）。
