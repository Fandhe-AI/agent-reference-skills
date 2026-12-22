# 無人実行の契約と判断ログ

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

離席中のランを朝に確かめるための記録を 2 つ残す。人間の承認フローを置き換えるものではなく、承認フローの内側で後から監査できる記録を増やすだけである。どちらも**書き込み専用**で、ホスト（Workflow スクリプト）は読まず、ゲート・再開・マージの判定に使わない。

| 記録 | 場所 | 書くとき |
|---|---|---|
| 契約 | 状態ファイル `_/issue-trees/<親>.json` の最上位 `contract` | ラン開始時の `state.sh init`（`state:init-all`）。ランごとに上書き |
| 判断ログ | `_/issue-trees/<親>.log.jsonl`（1 行 1 件・追記専用） | `init`（`run-start` 行）と、状態を `merge` で書くたび（`status` 行） |

どちらも `_/`（gitignore 済み）に置く。追加のエージェント呼び出しは無い（既存の `state:init-all` と `state:update` / `state:update-batch` の入力に相乗りする。時刻は `state.sh` が付ける）。`dryRun` と、open が 0 件で `init` を呼ばないランは何も書かない。

## 契約（contract）

ホストの純粋関数 `buildRunContract` が、検証済み args の正規化値だけから組む。認証情報・トークン・環境変数・Issue 本文由来の文は入れない。

| 欄 | 内容 |
|---|---|
| `version` / `parent` / `baseBranch` | 1 / 親イシュー番号 / base ブランチ |
| `goal` | 常に `implement-open-descendants` |
| `done` | 実効 autoMerge が真なら `merged`、偽なら `mergeable`（実効 = `autoMerge` かつ `externalChecks` と各 context が確定） |
| `allowed` | `worktree`・`push-feature-branch`・`pr-create`・`thread-reply-resolve`・`issue-close`。実効 autoMerge のときだけ `squash-merge` を足す |
| `forbidden` | `ruleset-change`・`repo-settings-change`・`no-verify`・`main-worktree-head-change` |
| `stops` | 止まる条件（脱出口）。`halt`・`rate`・`latch`・`baseRed`・`dep`・`gate`・`budget`・`fix-budget`。設定に応じて `skip-label`（skipLabels）・`phase-gate`（phaseGate）・`optin-latch`（optinTestCommands）を足す |
| `args` | `parallel`・`autoMergeRequested`・`autoMerge`（実効値）・`phaseGate`・`skipLabels`・`notifyBlocked`・`agentCallLimit`・`maxFixes`・`externalChecks`（context 名のみ） |
| `recordedAt` | `state.sh` が付ける時刻 |

`state.sh` は契約を検証し、外れたら捨てる（`init` 本体は成功し、前のランの `contract` も消す）。条件: オブジェクトで JSON 8192 B 以下・文字列は制御文字なしで 200 文字以下・配列は 100 要素以下・ネスト 3 段まで。ホストは長さをこの上限内へ切ってから渡す。

## 判断ログ（log.jsonl）

| 行 | 欄 |
|---|---|
| `run-start` | `ts`・`event`・`contract`（契約と同じ値） |
| `status` | `ts`・`event`・`issue`・`status`、任意で `pr`・`reason` |

- 許可キーは `event` / `issue` / `status` / `pr` / `reason` だけ。`event`・`status`・`reason` は `^[A-Za-z][A-Za-z0-9+-]{0,63}$`（`baseRed` のような camelCase と `halt+budget` のような `+` 連結を許す）に一致する固定語彙。`pr` は 0 以上の整数（15 桁以内）。
- **自由文は載せない**。`note`・`lastUnresolvedInfo`・halted の理由・エージェント由来の文・レビューコメント本文はここに入らない。`state.sh` が許可キーと正規表現で再検証し、外れた行は書かずに捨てる。これが「秘密情報を書かない」の構造的な保証である。
- `reason` は固定コードがその場で手に入る箇所だけが付ける。`skip-label`・`phase-gate`・`optin-latch`・`dep`・`fix-budget-exhausted`（`strandedKind` の語）・未着手の停止理由（`stopReasons` を `+` で連結）。それ以外の遷移は付けない（推測で付けない）。
- 行は状態の書き換えが**成功した後**にだけ追記する。状態に無い遷移をログが主張しない。

## 既知の限界

- 追記の失敗（パスが symlink・ディレクトリ・書けない）は stderr の警告だけで無視する。状態の書き込み結果（`STATE_RESULT`）は変えない（可用性優先）。ログに行が無いことは「遷移が無かった」の証明にならない。
- `StructuredOutput` 未返却で `runStateAgent` が同一プロンプトを再実行した場合、同じ内容の行が重複し得る。
- 並列書き込みの順序は `ts`（秒）では完全に決まらない。行の並びがファイル上の追記順である。
- ログは改ざん検知されない（ローカルファイル）。監査の根拠は GitHub 側の事実と突き合わせて確かめる。

## 朝の読み返し手順

1. 契約: `jq .contract _/issue-trees/<親>.json`。目標・許可・止まる条件が意図どおりか確かめる。
2. 遷移: `jq -c . _/issue-trees/<親>.log.jsonl`。各 issue の `status` と `reason` の並びを追う。
3. 突き合わせ: `merged` の主張は `gh pr view <pr> --json state,mergedAt` で、`blocked` の理由は状態ファイルの `note` で確かめる。エージェントの「レビュー通過」「マージ可能」はログに載らないので、PR のチェックとレビュー状態を GitHub で直接見る。
