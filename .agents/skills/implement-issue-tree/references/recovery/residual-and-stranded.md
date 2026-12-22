# 残置 worktree の容量予約・既存 PR の再利用・止まった PR・壊れた状態ファイル

本書は [recovery.md](../recovery.md)（索引）から分けた主題別ファイル。残置 worktree による容量予約の膨張と掃除・既存 PR の再利用・止まった PR の分類ごとの対処・状態ファイルが壊れている場合・最初からやり直す場合を置く。他のファイルの節を指すときはファイル名と節名で書く。

### 残置 worktree による容量予約の膨張と掃除（Issue #496）

**症状**: 実ディスク空き容量ゲートのログで、1 worktree あたりの予約が不自然に大きく（数十 GiB 単位）、未着手 leaf が一斉に `blocked` になる。実ディスクには十分な空きがあるのに新規着手が全件止まる場合、この症状を疑う。

**原因**: isolation worktree は、メイン worktree 配下の `<main>/.claude/worktrees/<runId>-N`（Claude Code の Workflow）か `<main>/_/worktrees/<runId>-N`（Codex ランナー）に作られる。前ランの worktree が削除されずに残っていると、その中身（依存関係・ビルド成果物込みで 1 件あたり数〜十数 GiB）がメイン worktree の du に丸ごと含まれ、実際には無関係な二重計上になる（ネストした残置分は別途、残置バイト軸の測定でも個別に計上済みのため、実際の容量が計上から漏れることはない）。加えて、この膨張した見積りが「縮めない」方針の高水位フィールド（`.perWorktreeByteReserveHighWater`）へ永続化されると、worktree を手動で掃除しても次ラン以降に膨張値が引き継がれ続ける。

**自動是正**: 2 段構えで自動的に是正される。(1) メイン worktree の内容測定（`measureMainWorktreeContentBytes`）が、メイン worktree 配下にあるネストした linked worktree のパスを検出し、その分を差し引いてから見積りを確定する。(2) ラン開始時に、永続化済みの高水位が旧形式（`perWorktreeByteReserveHighWaterVersion` が現行版と不一致）なら無効化し、現行版でも実測との乖離が大きい（残置実測サンプルが十分にあり、かつ永続化値が直近の見積りを大きく超える）場合は 1 ランあたり最大半減までの段階的引き下げを行う。いずれも自動処理であり、手動リセットは通常不要。

**手動掃除の手順（自動是正では回復しない・実行中のランが無いことを確認してから行う）**:

```bash
# 1. 対象を確認する
git worktree list --porcelain

# 2. 削除前に、未 push のコミットや未コミットの変更が無いことを確認する
#    （worktree パスは前段の出力から。<path> を置き換える）
#    pr-create / fix の worktree は detached HEAD や upstream 未設定のブランチのことがあり、
#    `@{u}` は解決できず失敗する。`--not --remotes` はどちらでも動き、upstream に依存しない
git -C <path> status --porcelain
git -C <path> log HEAD --not --remotes --oneline || echo "確認失敗: 削除を中止し原因を調べる"

# 3. failed / blocked のイシューが保持する worktree でないことも確認する
#    （状態ファイルの worktree フィールドと突き合わせる）
cat _/issue-trees/<親イシュー番号>.json | jq '.items | to_entries[] | {issue: .key, worktree: .value.worktree}'

# 4. 手順 2 の出力が空、かつ確認コマンドが成功（終了コード 0）した場合のみ次へ進む。
#    出力が 1 行でもある、またはコマンド自体が失敗した場合は削除しない。
#    上記いずれの保持理由も無いと確認できたパスのみ削除する
git worktree remove --force -- <path>

# 5. 未登録の残骸が無いか確認する（git worktree list に載っていないものだけを対象にする）
du -sh <main>/_/worktrees <main>/.claude/worktrees
ls <main>/_/worktrees <main>/.claude/worktrees
```

**high-water のリセット**（自動是正が効かない・手動で強制的に 0 へ戻したい場合のみ。通常は不要）:

```bash
tmp=$(mktemp "_/issue-trees/<親イシュー番号>.json.XXXXXX")
jq '.perWorktreeByteReserveHighWater = 0 | .perWorktreeByteReserveHighWaterVersion = 2' \
  _/issue-trees/<親イシュー番号>.json > "$tmp" && mv "$tmp" _/issue-trees/<親イシュー番号>.json

# 確認
jq '{hw: .perWorktreeByteReserveHighWater, v: .perWorktreeByteReserveHighWaterVersion}' \
  _/issue-trees/<親イシュー番号>.json
```

**既知の制約**: パス表記の揺れ（シンボリックリンク経由の `/var` と `/private/var` 等）でメイン worktree のパスとネストしたパスの接頭辞が一致しない場合、その linked worktree は除外されず過大見積りのまま残る（安全側にしか倒れない）。

**注意点**: `git worktree remove --force` は未コミットの変更を破棄する。状態ファイルの `.items` フィールドは手動編集の対象にしない（high-water 系のフィールドのみを触る）。

### 実装エージェントによる既存 PR・リモートブランチの再利用

実装エージェントは着手時に以下の順で回復手順（手順 0b）を実行する。

**0b-a（open PR 検索）**: `gh pr list --state open` でイシュー番号に対応する open PR が既に存在しないかを確認する。既存 PR が見つかった場合は新規 PR を作らず、そのブランチを取得して続きから作業し、そのブランチ名を branch として返す（実装フェーズの `prNumber` はホスト側で常に 0 として扱われるため PR 番号は返さない）。PR 番号の再利用は PR Create フェーズが担い、同じブランチに対する open PR を `gh pr list --state open --head <branch>` で再検出し、base ブランチと head sha の一致を検証したうえでその番号を `prNumber` として返す（検証の詳細は Step 5.5 参照）。これにより中断再開時や monitoring フォールバック時に重複 PR の作成も `gh pr create` の失敗も起きない。

**0b-b（リモートブランチ再利用）**: open PR が見つからない場合、`git ls-remote --heads origin` でイシュー番号を含むリモートブランチ（命名規約 `<type>/<N>-<short-name>`）が残っていないか確認する。「push 成功・PR 作成失敗」で残ったブランチを検出し、`git fetch origin <branch> && git checkout -B <branch> origin/<branch>` でそのブランチを取得して push 済みコミットを保持したまま続きを実装する。`origin/<base>` から新規作成し直さないため、push 済みコミットが孤児化しない。このブランチ名を branch として返し、prNumber は 0 のまま（PR は後続の PR Create フェーズが作成する）。

### 止まった PR（`strandedPrs`）の分類ごとの対処

ランの終了時に返却値 `strandedPrs` が空でなければ、PR 番号を持ったまま issue が merged / closed にならなかったものがある（PR 自体が open かは確かめていない。このランで MERGED・CLOSED を観測した PR は一覧に入らない）。分類（`kind`。状態ファイルの項目の `strandedKind` にも書かれる）ごとに次を行ってから、同じ args で再実行する。`blocked` の PR は次のランで monitoring から再開する。

| `kind` | 状況 | 対処 |
|--------|------|------|
| `base-red` | PR の HEAD で落ちたチェックが、base ブランチの最新コミットでも落ちていた（観測した証拠がある。または控えている名前が base の成功をまだ観測できていない）。fix を呼ばずに止め、新規着手も控えた | base の CI を直す（依存の更新など、承認が要る変更を含む）。直したら同じ args で再実行する（ラン開始時に base で確かめ、成功していれば控えない）。base の失敗とは別の原因だと分かっているなら `args.baseRedGate` を `false`（既定）にして再実行する（このゲートは `true` を指定したランだけで働く opt-in） |
| `out-of-scope-threads` | 未解決スレッドが、fix が対象外と記録したものだけになった | `threads` の URL と理由を読み、対象外でよければ返信して resolve する。直すなら直して push する（一覧が上限の 20 件で切れていた場合は、一覧の外の未解決スレッドも確かめる） |
| `fix-budget-exhausted` | fix の回数が上限（`args.maxFixes`）に届いた | 状態で分かれる。`blocked`（未解決スレッドが残っていた `unresolved-comments` 起点）は PR を確かめ、人がスレッドを解決するか、`args.maxFixes` を上げて再実行する（monitoring から再開し、保存済みの `fixCount` は引き継がれる）。`failed`（`needs-fix` = CI の失敗が上限に届いた起点）は monitoring の対象外で、`maxFixes` を上げても監視は再開しない。再実行は Recover から始まり、既存の open PR を再利用して `fixCount` は 0 から数え直す。先に人が PR を直してから再実行する |
| `observe-failed` | 監視が観測の失敗（gh の取得失敗）で止まり、`args.observeRetryWaitSeconds` 待って 2 回監視し直しても解消しなかった | GitHub の障害・API の残量・認証を確かめ、解消してから再実行する |
| `other` | 上のどれでもない（監視の中断・halt・照合不成立など） | `done` の note と終了ログで理由を確かめる |

### 状態ファイルが壊れている場合

状態ファイルが存在するが JSON パースに失敗している場合、**ワークフローはエラー停止する**（壊れたファイルを無視してフレッシュスタートすると重複 PR・重複実装が発生する危険があるため）。

エラーメッセージ例:
```
状態ファイル（_/issue-trees/42.json）の読み込みまたは JSON パースに失敗した。
ファイルを手動で確認・修復してから再実行すること。
削除してフレッシュスタートする場合は `rm _/issue-trees/42.json` を実行する。
```

対処方法:
```bash
# 状態ファイルの内容を確認する
cat _/issue-trees/42.json

# 修復できる場合: jq で検証・修正してから再実行
jq . _/issue-trees/42.json

# 完全にやり直す場合: 削除してから再実行（進捗は失われる）
rm _/issue-trees/42.json
```

### 最初からやり直す場合

状態ファイルを削除してから再実行する:

```bash
rm _/issue-trees/42.json
# 再実行
```
