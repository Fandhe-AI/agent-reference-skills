# 中断・失敗からの再開と StructuredOutput 未返却の fail-safe

本書は [recovery.md](../recovery.md)（索引）から分けた主題別ファイル。中断・失敗からの再開の流れと、StructuredOutput 未返却（Issue #465・#493）の fail-safeを置く。他のファイルの節を指すときはファイル名と節名で書く。

## 中断・失敗からの再開

実行中の状態は `_/issue-trees/<親イシュー番号>.json` に自動保存される。セッションが中断・強制終了した場合でも、**同じ `args` で再実行するだけで再開できる**。

```bash
# 状態ファイルの確認
cat _/issue-trees/42.json
```

状態ファイルの `status` フィールドは以下の値を取る:

| status | 意味 | 再開時の挙動 |
|--------|------|------------|
| `pending` | 未着手 | 最初から実行 |
| `planning` | 計画立案中（中断） | **Recover phase が残骸 worktree / branch の有無を確認**。残骸あり → continue（Implement で継続）/ discard（掃除して Plan から新規）に分岐。残骸なし → Plan から通常実行。PR 未作成のため重複 PR は発生しない |
| `implementing` | 実装中（中断） | **Recover phase が残骸 worktree / branch の有無を確認**。残骸あり → continue（Implement で継続）/ discard（掃除して Plan から新規）に分岐。残骸なし → Plan から通常実行。PR 未作成のため重複 PR は発生しない |
| `reviewing` | レビュー中（中断） | **Recover phase が残骸 worktree / branch の有無を確認**。残骸あり → continue（Implement で継続）/ discard（掃除して Plan から新規）に分岐。残骸なし → Plan から通常実行（impl 手順 0b-a で open PR を検索し、0b-b でリモートブランチを検出して回復する）。push 前 review フローのため PR 未作成 |
| `monitoring` | 監視中（中断） | **impl をスキップし monitor ループから再開**（PR 番号・ブランチ・fixCount・baseMergeCount・optinFixState を引き継ぐ。optinFixState は opt-in テスト宣言があるイシューのみ意味を持つ） |
| `merged` | マージ済み | スキップ（完了扱い） |
| `closed` | クローズ済み | スキップ（完了扱い） |
| `failed` | 失敗 | Recover phase が残骸の有無を確認して再実行（continue / discard に分岐） |
| `blocked` | 依存失敗・halted・Review/Merge 非収束（未解決レビューコメント・対象外コメント起因を含む、イシュー固有の品質ブロック。halt の連続カウントには乗せない）。監視エージェント由来の blocked はこの状態へ落ちるのが `blockedReason: quality` と `unbound`（手順 1 の PR 照合不成立。状態ファイルを書き換えない `state-unverified`）の場合で、`unrecoverable`（PR の未マージクローズ等）は `failed` になる。前提の外部完了（Issue CLOSED / PR MERGED）をラン中に検知した場合は `merged` / `closed` へ遷移し（この遷移自体は halt 後も継続する）、**halt 発生前に限り**下流を同一ラン内で再判定する。halt 後に検知した場合は遷移・状態記録は行われるが下流の同一ラン内再判定は行われず、次回ランで反映される（次回ランを待たずに解消するため本行の再開対象から外れる。この遷移で `merged` / `closed` へ落ちた項目の残置実装 worktree は、終了時 sweep（`worktree-sweep-recover.md` の「ラン終了時に worktree スイープを実行する」）の削除候補になる — 人手マージ済みのため契約上問題ないが、未コミット変更が残る想定は禁物）。Merge ループ中のエージェント呼び出し（monitor / merge-exec / merge-verify / base-merge / fix）が StructuredOutput を返さず終了した場合（例外・null 返却いずれも）も、Merge ループ突入時点で `pr` は必ず保存済みのため `blocked`（次回実行で monitoring 再開）に分類する。`failed`（Recover → 再実装）に倒すと重複 PR を作りうるため（詳細は下記「StructuredOutput 未返却時の fail-safe」節） | **`pr` 保存済み（PR 作成後の Merge 非収束）なら impl をスキップし monitor ループから再開**（PR 番号・ブランチ・fixCount・baseMergeCount・optinFixState を引き継ぐ。人間がレビュースレッドを resolve した後の再実行で既存 PR のマージ監視を続行する）。`pr` なし（依存失敗・push 前の Review 非収束等）は Recover phase が残骸の有無を確認して再実行（continue / discard に分岐）。Review 非収束の `blocked`（push 前のため `pr: 0`）は monitoring 再開ではなく必ずこの経路（Recover → 通常 Implement）から再着手する。ルートノード（verify-close）が StructuredOutput を返さず終了した場合は `pr` / `worktree` の概念がないため `blocked`（halt 非カウント）に分類し、次回実行時に verify-close を素のまま再実行する（冪等なため重複作用はない）。エージェントが応答した上で `closed: false` と判定した場合は `failed` |
| `skipped` | GitHub 側で closed 済み | スキップ（状態は変更しない。ただし人手マージ済みの実装 worktree は `worktree-sweep-recover.md` の「closed 後始末」で破棄し、状態を `merged` へ更新する） |

**ツリー外の前提イシュー待ちの `blocked`**: ツリー外の前提（`args.parent` 配下に無い `dependsOn` 番号）が open のため未着手になったイシューは `blocked`（`pr: 0`。PR 作成済みで monitoring 再開情報が有効な場合は `pr` を保持）で記録される。ツリー外前提の state は状態ファイルに保存せず毎ランの Tree フェーズで取得し直すため、前提を close してから同じ `args` で再実行すると、そのイシューは通常どおり着手（PR 作成済みなら monitor から再開）される。state を取得できなかった番号は open 扱いで待つ（fail-closed）ため、gh の認証・レート制限等の一過性要因なら解消後に再実行する。

**対象外ラベル待ちの `blocked`**（`args.skipLabels`。Issue #720）: ラベルが付いた open ノードは Plan / Implement を起動せず `blocked`（halt 非カウント。note は「対象外ラベル（<label>）のため未着手（close するかラベルを外して再実行すると着手する）」）で記録され、それを `dependsOn` に持つ後続・子の完了を待つ親も連鎖して `blocked` になる。ラベルは状態ファイルに保存せず毎ランの Tree フェーズで取得し直すため、**そのイシューを close するか、ラベルを外してから同じ `args` で再実行する**と、close は「すでに closed」として前提が満たされ、ラベルを外したイシューは通常どおり着手される。ラベルの一覧を取得できなかった場合（gh の認証・レート制限等）は、どのノードに付いているか分からないため、ノードごとの処理の前にランを停止する（fail-closed。Issue #1021。以前は全 open ノードを 1 件ずつ blocked にするために数百のエージェントを動かしていた）。原因が API 上限と確認できれば復帰まで待って取り直し（依存宣言の抽出と同じ規則）、待てない・なお取れないときは返却の `stoppedBeforeStart: true`・`reason: 'skip-labels-unavailable'`・`retry`（`resetAt`・`waitSeconds`）で止めた理由と再実行できる時刻を示す。状態ファイルへは何も書かないので、一過性要因を解消（`resetAt` の後）して同じ `args` で再実行する。ラン中に対象外ノードが外部で close された場合は、ラン中の前提完了プローブが検知して後続を再判定する。

`monitoring` 中断、および `pr` 保存済みの `blocked` からの再開では、保存された `pr`（PR 番号）・`branch`・`fixCount`（修正済み回数）・`baseMergeCount`（base 取り込み済み回数）を引き継いで monitor ループから再開する。`fixCount` の上限（`args.maxFixes`。既定 6 回）・`baseMergeCount` の上限（`args.maxBaseMerges`。既定 3）は、いずれも引き継いだ値に基づいて判定される（独立した 2 つの予算軸）。opt-in テスト宣言があるイシューでは `optinFixState`（`{ attempted: boolean, runs: [...], headSha }`。post-push fix が `pushed: true` を報告したラウンドごとに更新）も引き継ぎ、`restoreOptinFixState` がマージ前ゲート（`combineOptinRecordGate`）の判定材料 `lastFixOptin`（`{ runs, headSha }`）の初期値として復元する。`attempted: true` なのに `runs` を復元できない場合は宣言コマンド全件を `not-run` とみなし fail-closed で不合格にする。`headSha` が現在の HEAD の headRefOid と一致する場合のみ `runs` の非 pass がマージ前ゲートを不合格にする（PR 本文のマーカー自体が HEAD sha に束縛されているため、これは多層防御であり主防御ではない）。

`planning` / `implementing` / `reviewing` からの再開では、まず Recover phase が残骸 worktree / branch の有無を確認する。**残骸がある場合**は Recover が「途中作業を継続できるか」を判断し、continue なら既存 branch を checkout して Implement で継続、discard なら worktree と branch を掃除して Plan から新規実行する。**残骸がない場合**は通常の Plan → Implement から再実行する。いずれの経路でも push 前 review フローのため PR 未作成の状態で中断している。impl 手順 0b-a が既存 open PR のブランチを検出して続きから作業し、その PR 番号は PR Create フェーズが `--head <branch>` の再検出で引き継ぐ（重複 PR も `gh pr create` の失敗も起こさない）。「push 成功・PR 作成失敗」のケース（状態 `failed`・`branch` 保存済み）は `branch` が残骸として Recover phase を起動するため impl 手順 0b には到達しない。continue の回復 Implement は手順 2 で既存 branch を checkout した後、`git fetch origin <branch>:refs/remotes/origin/<branch>` → `git merge --ff-only refs/remotes/origin/<branch>` でローカルをリモート tip へ追従させ、push 済みの base 取り込みコミット（PR Create が detached HEAD から push しローカル ref を更新しないもの）を保持したまま回復する。ff 不能（分岐）なら `git merge --no-edit refs/remotes/origin/<branch>` でリモート tip を取り込み、force なしの通常 push で反映できる形に戻す。push 済みコミットは rebase・amend・reset・squash で書き換えない。それでも次の PR 作成が diverged で止まると、ローカルとリモートの sha を note に残して `blocked`（halt を数えない）になる。この状態は次ランでも Recover → continue に入る。人が止めるときは、どちらを正とするか確かめ、リモートを正とするならローカルの `refs/heads/<branch>` をリモートへ合わせてから再実行する（強制 push は人の判断でのみ行う）。

**重要遷移の書き込み検証と副作用の分離:** `reviewing`（branch / worktree の記録）と `monitoring`（`pr` の記録）への遷移は、失敗すると重複実装・重複 PR につながるため書き込み成功を検証し、1 回リトライしても失敗する場合は先へ進まず終端する。この検証は通常経路だけでなく Recover の continue 経路（回復 Implement 後の `reviewing` 遷移）にも同じ契約で適用される。このとき **worktree 削除を同じ `updateState` 呼び出しに載せない**。`updateState` は「JSON マージ」と「掃除」の AND を 1 つの `ok` として返すため、状態書き込みは成功して削除だけが失敗した場合（worktree が locked、Recover の discard で既に削除済み等）でも書き込み失敗と誤認され、正常に実装できたイシューが `failed` 終端になる。旧 worktree の削除は書き込み成功後に別呼び出し（`preserveWorktreeField: true`）で非致命的に行い、失敗はラン終了時の最終スイープに委ねる。同様に、Low 指摘の PR コメント投稿は `monitoring` 遷移（`pr` の永続化）より**後**に、かつ try/catch 付きで行う（投稿失敗・例外で PR 番号が未保存のまま `failed` 終端になると、次回実行が monitoring 再開経路へ入れず既存 PR を放置したまま重複 PR を作りうる）。

### StructuredOutput 未返却時の fail-safe（Issue #465）

Merge ループ（`runMergeLoop` = monitor → merge-exec → merge-verify → base-merge → fix の反復）に
入る時点で、対象イシューの PR は必ず作成済みである（`impl.prNumber` は `runImplement` が PR 作成
成功後にのみ `runMergeLoop` を呼ぶため、ループ内では常に truthy）。この agent 呼び出しが
StructuredOutput を返さず終了した（呼び出し先が `null` / `undefined` を返す、または
`isolation: 'worktree'` 経由の呼び出しが例外で reject する）場合、host 側は例外・null 返却の
いずれも同じ経路へ合流させたうえで `blocked`（次回実行の monitoring 再開）へ分類する。`failed`
（Recover → 通常 Implement 経路。再 PR 作成を含む）に倒すと、既に存在する PR に対して重複 PR を
作りうるため。

対象は「PR が既に存在する Merge ループ内」に限る。**Plan / Implement / Review / Recover /
PR Create（PR 作成前。`pr: 0`）の失敗分類には一切触れない**。これらは `failed`
（halt カウント対象）のままであり、システミックなモデル障害は依然として「3 イシュー連続失敗で
新規着手停止」に到達する（halt 防御はこの fail-safe の影響を受けない）。monitor に限り、null・例外のとき 1 回だけ即時再試行する（Issue #531）。monitor は `gh run rerun --failed` や `gh pr comment` 投稿といった副作用を実行し得るため、再試行は書き込みを禁止する観測専用の指示を付けた同一プロンプトで行い、flaky 再実行 1 回の上限を超えないようにする（副作用が必要なら `blocked` / `quality` で返す）。書き込みを伴う fix は 1 回目が push 済みの可能性があり、再実行すると pushed:false の no-op でホストが push と thread resolve を把握できなくなるため再試行せず従来どおり `blocked` へ倒す。再試行後も失敗した場合の `blocked` と、それ以外の経路では
このランの中で自動リトライを一切行わない（`monitorsLeft` の消費は起こるが、ただちに終端する）。効果は「次回実行が
Recover→再実装ではなく monitoring 再開に入れるようになる」ことだけであり、実行者（人間）の
トリガーなしに勝手に再試行され続けるものではない。

ルートノード（verify-close）は `pr` / `worktree` の概念を持たない冪等な検証のため、
StructuredOutput 未返却は `blocked`（halt 非カウント）に分類し、次回実行時に verify-close を
素のまま再実行する（重複作用は起きない）。エージェントが応答した上で `closed: false` と判定した
場合（「まだ子イシューが残っている」等の実際の判定）は `failed`。

### state 書込みエージェント自身の StructuredOutput 未返却（Issue #493）

前節の fail-safe は Merge ループ内のエージェント（monitor / merge-exec / merge-verify /
base-merge / fix）の未返却だけを対象にしており、**状態ファイル書込みを担う state 系エージェント
自身**（`state:update` / `state:update-batch` / `state:cleanup` / `state:init-all` / `state:high-water` / `state:load`。
いずれも既定 haiku）の未返却は救えない。このエージェントが StructuredOutput を返さず終了すると、
実装済み・PR 作成済みの item まで catch-all の `failed`（halt カウント対象）に落ち得る。

state 系呼び出しは共通ヘルパー `runStateAgent` を経由する。haiku が例外・`null`・schema 不適合
（StructuredOutput 未返却相当）で終わった場合、**同一プロンプト文字列（バイト一致・patch を
組み直さない）で 1 回だけ sonnet へフォールバックする**。haiku・sonnet とも失敗した場合のみ
`outputMissing: true` として呼び出し元へ返す（例外は投げない）。フォールバックのリトライが
安全な理由は、state 系操作がいずれも冪等（patch の再マージは同値になる・worktree/branch 削除は
実在確認してから行う・高水位は縮めない・初期化は既存エントリを上書きしない）であるため。

`outputMissing` は次のように終端 status へ写像する（純粋関数 `classifyStateWriteFailureStatus`
に一元化）:

- state 書込みエージェントが haiku / sonnet とも StructuredOutput を返さなかった
  （`outputMissing: true`）かつ PR 未作成（`prNumber` が 0 以下）→ **`blocked`**（halt 非
  カウント）。push 前の遷移（reviewing 遷移・Recover の掃除ゲート）は状態ファイルへ書けなかった
  可能性があるが、PR がまだ存在しないため再実装しても重複 PR の危険はなく、次回実行時は状態
  ファイルの既存値（`implementing` 等）から Recover 経由で再開する。
- `outputMissing: true` かつ PR が既に存在する（`prNumber > 0`。PR 作成後の monitoring 遷移）
  場合は、この `blocked` 遷移自体の状態ファイルへの永続化（`terminalSaved`）が確認できたときに
  限り **`blocked`** とする。永続化できていなければ **`failed`**（halt カウント対象）に倒す。
  永続化されないまま `blocked` として扱うと、状態
  ファイルに `pr` が残らず次回実行が monitoring を再開できず、通常 dispatch から再実装・PR 再
  作成に進み得るため。
- 状態書込みエージェントが応答した上でのシステム的な失敗（`ok: false`。jq 失敗・権限不足等）は
  **`failed`**（halt カウント対象）を維持する。フォールバックで隠さない。

`runOne` の catch-all（想定外の例外）も同様の理由で分類する。PR 作成成功直後・monitoring 再開時
に issue 番号→PR 番号を記録する `knownPrByIssue` を参照し、PR が既に存在する場合は想定外の例外を
`blocked`（次回 monitoring 再開）に倒し、PR 未作成の想定外例外は `failed` を維持する
（純粋関数 `classifyUncaughtFailureStatus`）。

`state:load`（Restore フェーズの状態ファイル読込・初期化）が haiku / sonnet とも未返却の場合は
停止する（fail-closed は維持。壊れた・未永続化の状態で続行すると重複 PR・重複実装の危険がある）。
ただし文言は「初期化に失敗した」という誤ったメッセージにはせず、未返却専用の案内（ファイル自体の
破損ではないため、そのまま再実行すればよい旨）にする。
