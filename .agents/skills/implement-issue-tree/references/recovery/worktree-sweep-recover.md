# worktree の自動削除（ランの終了時のスイープ・closed 後始末・孤立の検出・Recover）

本書は [recovery.md](../recovery.md)（索引）から分けた主題別ファイル。worktree の自動削除の続き（ラン終了時のスイープ・closed 後始末・実体の無い登録の prune・孤立 worktree の検出・Recover による残骸の処理）を置く。他のファイルの節を指すときはファイル名と節名で書く。

### worktree の自動削除（続き: ラン終了時のスイープ・closed 後始末・孤立 worktree）

**ラン終了時に worktree スイープを実行する**。書き込み失敗等で個別の削除経路が取りこぼした残骸を回収する最終防衛線で、クローズ（merged / closed）したイシューの実装 worktree（impl / fix）を残さない。使い捨て worktree（review / pr-create）はスイープの対象外で、merged 確定時の削除（`worktree-delete.md` の「worktree の自動削除」）で消えなかったものはログ一覧から手動で掃除する。削除対象は**本ラン内で削除を試みたパスの集合**と、孤立 worktree スキャンでブランチ名一致・merged / closed 確定したものに限り、`git worktree list` に実在するものだけを削除する。「観測した全パスから保持リストを引く」方式（書き込み失敗した実装中の worktree が未コミット変更ごと消える）と、命名規約からのパス推測（並行ラン・手動の worktree を巻き込む）は採らない。観測がゼロなら何も消さない。failed / blocked / monitoring が記録した worktree は保持し、ブランチは削除しない（未 push のコミットを持ち得るため、寿命を worktree と切り離す）。結果は返却値 `sweptWorktrees`。削除候補への登録は削除エージェント呼び出しより**前**（`updateState` の `cleanupWorktree`）に行うので、状態の書き込みが失敗しても候補に残る。

**人手マージで自動 close した実装ノードの後始末（closed 後始末。Issue #632）**。既定の `autoMerge: false` で止まった PR を人手でマージすると `Closes #N` でイシューが自動 close し、再実行はそのノードを「すでに closed」で skip する。この skip は終了時 sweep の対象外のため、状態が `blocked` / `monitoring` で `worktree` と `pr`（無ければ `unverifiedPr`）を記録した実装ノード（`kind: implement`）に限り、skip の直後に次の順で後始末する。

1. PR を `pr-bind`（`checkPrBinding` と同じ結び付きの照合）で取得し、`state == MERGED` と `headRefOid`（40 桁）を確かめる。
2. `worktree-remove.sh remove --mode discard --path <worktree> --head <headRefOid>` で破棄する。discard なので汚れ・初期化済み submodule・lock は保持し `--force` を使わず、ブランチは消さない（ignore 対象だけが残る worktree は汚れに数えない）。`--head` は worktree の HEAD を読み、違えば `retained-head-mismatch`、一致でも detached なら `retained-detached` で保持する（`headRefOid` は自己申告で、detached 上の未 push のコミットは消すと失われる。squash マージは base との差分で未 push を見分けられないため、PR の head との一致を根拠にする）。
3. 削除できたとき（worktree が既に無い `not-registered` を含む）だけ、状態を `merged`（`pr` 確定・`unverifiedPr: 0`・`worktree: ""`）へ更新する。掃除を先に行うのは、保持された場合に `blocked` / `monitoring` のまま再試行の入口を残すため。

次のいずれかでは**status も worktree も触らず**ログと skip エントリの note に理由だけを残す: 未マージの CLOSED・結び付き不成立・`headRefOid` を取得できない・HEAD 不一致・detached・lock・汚れ・掃除の結果なし・dryRun・状態の内容照合不成立（`state-unverified` を含む）。命名規約外のブランチ名の PR（`unverifiedPr` だけの項目）も何も消さない。HEAD が PR の head と違う worktree（Update branch の後にマージした PR、別 worktree から fix を push した PR など）は保持されるので、中身を確認して手動で削除する。保持した worktree は残置の件数・バイトに数えるが、計上済み（開始時の観測・置換で引き継いだパス・台帳。`isWorktreeCounted`）のパスは `recordRetainedWorktree` が重ねて載せない。置換で引き継いだパスの保持は `noteSlotRetained` が覚えて返却の `retainedWorktrees` に出る。この保持分の残置件数は同一ラン内で減らないので（merged 確定時の使い捨ての削除だけは件数を減らす）、上限の解除は次のランになる。後始末は best-effort で、ノードは完了扱いのまま。

**後始末の上限と再試行**。成立しない候補は状態が変わらず毎ラン再試行され、1 件あたり 2〜3 回（最大 6 回）のエージェント呼び出しを使うため、2 つの歯止めを設ける。

- (a) 1 ランで試みる候補は最大 10 件（`CLOSED_CLEANUP_PER_RUN_MAX`）で、**試行回数の少ない順**（未試行が先・同数はキュー順）に試す。一過性の結果（OPEN・fork・pr-bind の部分取得や失敗・`retained-locked`・`retained-unobservable` など）は記録されず、キュー順だと先頭 10 件が毎ラン枠を使い切って後ろが `defer-cap` のままになる。そのため試した候補の項目へ `closedCleanupAttempts: <整数>`（記録されずに終わった試行の回数。ランタイムに `Date.now()` が無いので時刻でなく回数）を書く（`status`・`worktree`・`pr` は書かず、書けなくても後始末は壊れない）。超過分と予算不足（残りが 6 + 20 回未満。着手し得る open の実装ノードが残るときはその 1 件分の 30 回も予約）の見送りは次のランへ回り、件数は結果の `closedCleanup`（`run` / `defer-cap` / `defer-budget`）に出る。
- (b) 決定的に成立しなかった候補は、項目に `closedCleanupTried: { pr, worktree, reason }` を書き、同じ `pr` と `worktree` の間は次のランから再試行しない（`closedCleanupAttempts` は順番を回すだけで、こちらが再試行そのものを止める）。`reason` は次の 3 値。
  - `binding`: pr-bind の 4 項目（`isCrossRepository` が false・`baseRefName` と `headRefName` が空でない・`closingIssues` に取得不能の `-1` がない）をすべて取得できたうえで結び付きが成立しないとき。部分取得は番兵を含み得るので記録しない。`isCrossRepository: true` は取得不能の既定値と本物の fork が区別できないので、fork も記録しない。
  - `not-merged`: 未マージの CLOSED。
  - `retained`: 掃除の結果行の `worktree` が `retained-dirty` / `retained-submodule` / `retained-head-mismatch` / `retained-detached` / `retained-broken` / `retained-unregistered` のとき。`retained-broken`（`.git` 破損・git の対象が worktree 自身でない）は読み直しても解消しない。`retained-head-mismatch` は unborn の HEAD への `--head` を、`retained-detached` は実体の無い detached・HEAD 0000… の登録を含む。一過性か区別できない失敗は、毎ランの pr-bind と掃除のやり直しで `defer-cap` が詰まるより安全なので記録側へ倒す。
- **記録しない一過性の失敗**: `retained-locked`（生きている lock。セッション終了で外れ得る）・`retained-unobservable`（`git status` の失敗など観測の失敗で、汚れや不一致を確認したわけではない）・PR の取得失敗・`headRefOid` の取得失敗・掃除の結果なし・非 0 終了・launcher の不一致（`run-verified.sh` の exit 3 / 4）・例外・OPEN の PR。記録は書かず、(a) の `closedCleanupAttempts` だけを増やして次のランで再試行する。

記録が今の `pr` と `worktree` に一致する間、その候補は次のランから飛ばされる（`pr-bind` も起動しない）。`status`・`worktree`・`pr` は書き換えないので、保持した worktree が sweep や孤立スキャンで消える経路は増えない。**記録が再試行を止める条件はファイルシステムではなく記録そのもの**で、人が worktree を直したり削除したりしても記録が残る限り再試行されない。再試行したいときは `_/issue-trees/<親>.json` の該当項目から `closedCleanupTried` を消す（`jq 'del(.items["<N>"].closedCleanupTried)'`。他の実行が走っていないときに行う）。`pr` か `worktree` が別の値に更新された項目（Recover で新しい worktree を作った場合など）は記録が古くなり、自動的に再び候補になる。

**実体の無い登録と全体の prune（Issue #641）**。人が worktree を手で消すと git の登録だけが残る。`worktree-remove.sh` の全体 `git worktree prune` は `safe_prune` の 1 か所だけで、実体の無い登録のうち detached または HEAD が 0000…（ブランチ ref が無く、登録がコミットの唯一の参照かもしれない）のものが 1 件でもあればスキップする（結果の `pruneSkipped`）。**そのような登録が残る間は、ほかの実体の無い登録も prune されず**、残置上限の件数軸（prunable も数える）に効き続ける。対象に結び付いた登録は prune に頼らず 1 件ずつ消す（`--branch` を持つ登録を `git worktree remove` で消してからブランチを消す。lock あり・detached・HEAD 0000… は消さず、`holder` に保持の語を出してブランチも残す。`--path` の結果は上書きしない）。prune は実際に何かを消したときだけ走る。登録は無いが実体のあるパスは、closed 後始末（`--head`）や Recover（`--expect-branch`）で `retained-unregistered` として保持し、merged にして追跡から外さない。

残りを手で片づける手順は次のとおり。コミットが要るなら先に救済 ref を作り、**ref ができたことを `git rev-parse --verify refs/heads/<救済名>` で確かめてから**、その登録を `git worktree remove -- <パス>`（lock があれば先に `git worktree unlock -- <パス>`）で消す。手動の全体 `git worktree prune` は使わない（未救済の登録も消えてコミットを失う。使うなら `git worktree list --porcelain` で実体の無い登録をすべて確かめ、detached・HEAD 0000… の登録がすべて救済不要か救済 ref 作成済みのときに限る）。救済 ref の sha の取り方は 2 通りある。

1. 通常の detached: `git worktree list --porcelain` の該当エントリの `HEAD` の sha を使い、`git branch <救済名> <sha>` で拾う。
2. HEAD が `0000…`: porcelain の sha はコミットを指さないので使えない。worktree 管理ディレクトリ（`$(git rev-parse --git-common-dir)/worktrees/<名前>`。`<名前>` は `ls` で探す）の HEAD の reflog から取る。`sha="$(tail -n 1 "$(git rev-parse --git-common-dir)/worktrees/<名前>/logs/HEAD" | awk '{print $2}')"` が最後に HEAD が指したコミット（各行は `旧sha 新sha …`）で、`git branch <救済名> "${sha}"` で拾う（`git log -g` はこの形で HEAD を解決できない）。reflog が無い・空のとき（`core.logAllRefUpdates=false` など）は救済できない。

git の auto-gc は `gc.worktreePruneExpire`（既定 3 か月）を過ぎた実体の無い登録を prune するので、登録による保全には時間の限りがある。

**孤立 worktree の自動検出（orphan scan）**。エージェントが worktree 作成後・`worktreePath` 返却前にクラッシュすると、パスがどこにも載らず checkout 済みの branch だけが残り、次回の checkout を失敗させ続けることがある。ラン開始時と終了時に `git worktree list --porcelain` を取得し、ブランチ名（`<type>/<issueNumber>-<short-name>`）の一致だけを根拠に実行キューの issue 番号と照合する（命名規約からの推測はしない）。開始時の一致は状態ファイルへ記録して Recover の対象にし、終了時の一致は、対応イシューが merged / closed 確定なら削除候補へ、それ以外（failed 等）は削除せず記録して次回 Recover に委ねる。

**中断・失敗後の残骸 worktree は、再実行時に Recover phase が自動処理する**。continue 判定の残骸は worktree を削除してから Implement で既存 branch を checkout し、discard 判定（空 worktree・方向違い等）は worktree と branch を削除する。ただし削除は continue / discard いずれの経路でも「Recover の `wipCommitted: true` 申告」と「ホスト側の読み取り専用エージェントによる未 commit 変更なしの実測」の**両方**を満たした場合にのみ実行する（Step 2 の削除ゲート参照）。満たせない場合は削除せず `failed` で保全し、次回ランの Recover に委ねる。手動で worktree を削除したり、削除確認に答えたりする必要はない。

**規約外ブランチで継続できず `blocked` にした後に、人が worktree を削除して再実行する場合**（Issue #637）。Recover が discard・`worktreeMissing`・保存済みと解決のブランチがどちらも空のときだけ、ホストが `worktree-remove.sh check-absent`（削除を一切しない）を 1 回呼ぶ。

- `absent`（登録も実体も無い）: 何も呼ばず、状態を `planning`（branch・worktree 空・`pr: 0`）にして新規 Plan へ進み、旧パスを後続の superseded 掃除へ渡さない。
- `prunable`（登録だけ残り、lock なし・ブランチ上）: planning の前に `worktree-remove.sh remove --mode discard --path <旧パス> --require-missing` を 1 回（`--branch` なし = ブランチ ref は残す）呼んで旧登録だけを片づける。`--require-missing` は確認と削除が別プロセスであることの TOCTOU（確認後にそのパスへ worktree が作り直される）を塞ぎ、削除の直前に同じプロセスで実在を読んで、実体があれば `retained-present`（登録が無いのに実体があれば `retained-unregistered`、有無を確かめられなければ `retained-unobservable`）で何も消さない。結果が `removed` でなくても planning へ進み、保持した旧パスは残置の台帳に載せ、ログに『実体が作り直された場合を含み、その実体は消していない』と残す（状態の `worktree` 記録は保持の間は消えず、最終スイープの候補にもならない）。
- 実体がある・detached や lock のある prunable・判定できない・結果なし: 何も削除せず `failed` で止まる。

このモードは prune をしない。パスは照合の前に正規化し（末尾の `/` と `/.`・連続する `/`・途中の `/./` を畳む。`..` は入力検証が拒否する）、大小だけが違う登録との一致は `unknown` で保全する。ホストはラン開始時に特定したメイン worktree を `--repo-root` で渡し、スクリプトが共通 git ディレクトリを照合する（違う・求められないときは `unknown`。別のリポジトリで実行されても `absent` に倒れない）。`prunable-detached`（HEAD が detached または `0000…`）が 1 件でもあれば `remove` と `sweep` の自動の全体 prune はスキップされるので、並列ランの別イシューの掃除では消えない。止まったときの手当ては語ごとに違う。

- `prunable-detached`: 先に救済 ref を作ってから登録を片づける（手順は「実体の無い登録と全体の prune」の段落。拾った後は対象を指定した `git worktree remove -- <パス>` で消し、全体の prune は使わない）。
- `prunable-locked`: 媒体が戻らないと確かめてから unlock する。unlock 後は HEAD がブランチ上なら lock なしの `prunable` として自動で進み、detached や `0000…` なら `prunable-detached` になって上の手当てが要る。
- `present` / `unregistered-present`: 実体を手で確かめて、削除または退避してから再実行する。

**failed / blocked の worktree のうち Recover が discard と判定しなかったものは削除しない**（デバッグ・手動再開用に残る）。不要になった場合は状態ファイルの `worktree` フィールドを参照して手動で削除する:

```bash
# 状態ファイルで worktree パスを確認
cat _/issue-trees/42.json | jq '.items | to_entries[] | select(.value.status == "failed") | {issue: .key, worktree: .value.worktree}'

# 手動削除
git worktree remove -- <worktree-path>
```
