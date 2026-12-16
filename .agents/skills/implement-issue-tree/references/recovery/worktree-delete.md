# worktree の自動削除（merged 確定時・残置の上限・不採用案）

本書は [recovery.md](../recovery.md)（索引）から分けた主題別ファイル。worktree の自動削除（merged 確定時の削除・残置総数の上限・不採用案）を置く。他のファイルの節を指すときはファイル名と節名で書く。

### worktree の自動削除

**merged 確定時**に、状態ファイルの更新に続けて worktree を自動削除する。削除は `scripts/worktree-remove.sh remove --mode superseded` の 1 回の呼び出しで行い（squash merge 済みのため汚れていても `git worktree remove --force` で消す）、登録の確認・lock の扱い・汚れの確認・削除・`git worktree prune` を同じプロセスで行う。削除できた（または元から無い）ときだけ、状態ファイルの `worktree` フィールドを空文字に更新するため、残骸の有無を状態ファイルから判別できる。保持した worktree の記録は消さない。**lock は `claude agent … (pid N)` の形で pid のプロセスが無いときだけ外す**（生きている agent の worktree と手動の lock は外さず保持する）。submodule に未記録の変更がある worktree、メイン worktree、登録されていないパスも消さない。`rm -rf` へのフォールバックは持たず、消せなかったものは保持して報告し、次回ランのスイープか手動に任せる（非致命）。詳細は `../script-trust-worktree.md` の「第 7 弾」節。

**fix のたびに古い worktree は削除され、常に最新の 1 つだけが追跡される**。fix エージェントも `isolation: 'worktree'` で動作するため、fix のたびに新しい worktree が作成される。fix 完了後に旧 worktree を自動削除し、状態ファイルの `worktree` フィールドを新しいパスに更新する。これにより fix を複数回繰り返しても残骸 worktree が蓄積しない。

**review / security-review / pr-create の使い捨て worktree は、merged 確定時にだけ照合つきで削除を試みる**。削除に使えるのはエージェントが返した `worktreePath` だけで、これは「そのエージェント用に作られた」ことをホストが確認できない自己申告値である。誤応答やレビュー対象テキスト経由のプロンプトインジェクションで並列実装中の別イシューの worktree パスを返させると、未コミットの実装成果ごと失うため、削除は次の条件をすべて満たすものに限る。

- **走る条件**: 本ランの merge-exec が新規にマージし（`autoMerge: true` の経路）、merge-gate の封筒と merge-verify の独立観測で head を裏付けたとき（`execReason === 'merged'`）だけ。`--head` に渡す sha はこの観測値だけで、checks 封筒の head・エージェントの申告値は使わない。既定の `autoMerge: false`（人手マージ）、closed 後始末（Issue #632）、already-merged の回復経路、初回にマージ済みでクローズを確認できず次のラウンドが already-merged 経路になった場合では走らない（head が空になり、ログに見送りを出す）。台帳（`ephemeralWorktrees`）はラン内のメモリにしか無いため、前のランで作った分（中断後の再実行・monitoring 再開を含む）も対象にならず、ラン開始時の観測として数えられる。
- **対象**: kind が `review`・`security-review`・`pr-create` の台帳エントリだけ（`EPHEMERAL_REMOVABLE_KINDS`）。`fix-terminal`・`base-merge` などは記録のみ。
- **削除と同じプロセスでの照合**: `scripts/worktree-remove.sh remove --mode ephemeral` が、保護パス（`--exclude`。ほかのイシューの状態・台帳・開始時の残置・引き継ぎ・現行の実装 worktree・メイン）に当たらない、ブランチ上ではなく detached、HEAD が `--head` と一致、汚れ・初期化済み submodule なし（`--force` は使わない）、lock が外れている（生存する lock なら保持）、登録済み・メインでもカレントの中でもない、をすべて確かめてから消す。詳細は `../script-trust-worktree.md` の「第 7 弾」節。lock の挙動（Claude Code のサブエージェントの worktree は 2026-12-14 の観測で実行中だけ lock され終了後は外れる）はこの文書では実測済みとせず、外れていれば削除でき、外れていなければ `retained-locked` で保持される。
- **見送り**: 状態ファイルの内容照合が全件成立していない（ほかのイシューの worktree を判別できない）、エージェント呼び出しの予算に余裕がない、パスを引用できない（`(検証不可:` の記録・空パス）ときは削除を試みない。
- **保持・結果なし・例外は非致命**: イシューの状態と結果は変えず、台帳に残して警告ログを出す。`updateState` の `cleanupWorktree` を経由しないので、最終スイープ（`sweepClosedWorktrees`）の削除対象にも入らない。

**手動で消すものが残る場合**: 次は消えずに残る。前のラウンドの review・base 取り込みの前の review・base 取り込みを挟んだ pr-create（HEAD がマージ済み head と違い `retained-head-mismatch`）、汚れ・初期化済み submodule・生きている lock があるもの（`retained-dirty`・`retained-submodule`・`retained-locked`）、上の「走らない」経路で残ったもの、`fix-terminal`・`base-merge`、前のランのもの。これらはラン終了時のログ一覧と返却値 `ephemeralWorktrees`（`removed` の印が無い使い捨て）に載るので、中身を確かめてから `git worktree remove -- <パス>` で手動削除する。

今回の方式は、下の不採用案（nonce 案）とは別物である。自己申告のパスに所持証明を求めない代わりに、ホストが観測したマージ済み head との一致・detached・汚れなし・保護パスの除外を、削除と同じプロセスで確かめる。

**削除できない分（保持・対象外の kind・走らない経路・前のラン）に備えて、残置総数の上限 + fail-closed 停止でディスク枯渇を防ぐ**。

- **件数軸**: ラン開始時に横断スキャン（`scanOrphanWorktrees`）で過去ラン分も含む物理総数（メイン worktree のみ除外。追跡済みも数える）を観測し、`maxResidualWorktrees`（既定 100・`0` で無効）を**超過**していたら新規イシューの着手を fail-closed で停止する（削除はしない。実行中イシューの継続は止めない）。停止時のレポートの残置パス一覧を `git worktree list` で確認し、不要なものを `git worktree remove` で手動削除してから再実行する。
- **観測失敗は停止側に倒す**: スキャン失敗（ゲート有効時）は `newStartSuppressed` で新規着手を停止する（返却値 `residualWorktrees.observed: false`）。一覧は LLM の転記なので、別エージェントが独立取得した総数（`countWorktreeRecords`）と件数照合し、不一致・取得失敗も観測失敗とする。不一致は最大 3 組まで取り直し、一致した組が得られないときだけ失敗とする（並行ランによる一時的な食い違いで止めないため。Issue #735）。
- **ラン中の積み増し**: 新規着手と monitoring 再開（`item.kind === 'implement'` のみ）の直前に毎回「開始時観測 + 本ラン積み増し（台帳のうち削除を確認していない件数 `liveLedgerCount`）+ 未到達分の予約」を上限と再評価する（予約起因は defer・実測超過は恒久停止）。予約は新規着手 1 件あたり `EPHEMERAL_RESERVE_PER_NEW_START`（現在 6 = implement 1 + review 3 + pr-create 1 + fix-routing-error 1。`EPHEMERAL_KIND_MAX` の合計）、monitoring 再開 1 件あたり `EPHEMERAL_RESERVE_PER_MONITORING_RESUME`（1）で、実記録数を差し引いて計上する。生成経路を足すときは `EPHEMERAL_KIND_MAX` への宣言が必須（未宣言 kind は警告）。fix は旧 worktree cleanup とのペアで純増しないが、旧が保持されたときは両方を台帳へ載せる（`../script-trust-worktree.md` の第 7 弾「既知の挙動」）。
- ラン終了時は残置総数と上限比率をレポートし、8 割接近で早期警告を出す（返却値 `residualWorktrees`）。

**バイト軸**: 件数軸の既定値は 1 リポジトリの実測（≈ 3.4 MB/件）に基づき、配布先ごとの消費差を捉えられないため、第 2 軸として `maxResidualWorktreeBytes`（既定 50 GiB）を併用する。判定は件数軸との OR で、残置パス全件へ `du -sk` を実行して合計する。測定不能（1 件でも失敗）は 0 で補わず観測失敗として fail-closed に倒す。

- 予約は件数軸と同形で、単位は `perWorktreeByteReserve`（1 worktree あたりのバイト floor）に未確定台帳件数を乗じた量（`projectResidualBytes`）。floor は `maxResidualWorktreeBytes / EPHEMERAL_RESERVE_PER_NEW_START` にクランプ済みで、メイン worktree の測定値が gitignored な成果物で過大になっても、残置 0 件の 1 件目が予約だけで恒久停止しない。
- merged 確定時の削除で消えた分は projection から差し引く（基準以降に足されて削除を確認した件数 `removedUnbaselined`）。基準以前の分が消えたときは `byteBaselineStale` を立て、`BYTE_REMEASURE_LEDGER_INTERVAL` の間引きに関係なく次の測り直しで基準を下げる。
- 開始時観測の失敗（`residualBytesObserved === false`）は、新規着手は `newStartSuppressed` で当該ラン全体を恒久停止し、monitoring 再開は `monitoringResumeGateDeferred` で当該周回だけ defer する（2 つは独立した機構）。
- floor を超える実消費の成長は、`remeasureResidualBytesIfDue`（`BYTE_REMEASURE_LEDGER_INTERVAL` 件ごと）と、新規着手（implement）直前の `remeasureResidualBytesNow` が `du` を再実行して拾う。再測定の失敗は `newStartSuppressed` に倒す。
- 全件測定は成功し、空き容量ゲート専用の `rawPerWorktreeByteReserve` の更新用測定だけが失敗した場合は `lastByteRemeasureOutcome.reserveStale = true` を立てるだけで `failed` にしない。monitoring 再開の defer は `failed || exceeded || reserveStale` の OR で、当該周回限り（次回の更新成功で戻る）。

**実ディスク空き容量ゲート（`df` 実測）**: `df` の値は次の実測までキャッシュされるため、`projectFreeDiskReserveBytes` が実測時の台帳長（`freeDiskMeasuredAtLedgerCount`）と判定直前との差分を「未測定の増分」として必要バイト数へ足す。

**`worktreePath` の省略・空文字による台帳の未検証エントリ**（`path: ''`）は、実測失敗ではなく物理一覧フォールバックで回復する。1 件で測定を失敗させると verify-close を含む新規着手全体が恒久停止するためである。`buildPhysicalByteMeasureTargets` が `git worktree list --porcelain` の物理一覧（メイン worktree を除く全件・独立カウントとの件数照合付き）へ測定対象を差し替える。バイト軸は総消費の測定で帰属特定は要らず（review / pr-create / fix は detached で branch 照合できず、命名照合もホストが `runId` を得られず使えない）、一覧は並行ラン・手動 worktree を含んで過大側にしかずれない。得たパスは**測定専用**で削除経路（`sweepEligiblePaths`・cleanup・`git worktree remove`）には流さない。一覧取得不成立・件数不一致・`sanitizeWorktreePath` を通らないパスの混入でフォールバックが成立しないときだけ `newStartSuppressed` で停止する。4 エージェントスキーマ（`IMPL_SCHEMA` / `REVIEW_SCHEMA` / `PR_CREATE_SCHEMA` / `FIX_SCHEMA`）は `worktreePath` を `required` とし、省略自体を減らす。

検討して不採用とした自動削除の代替案:

| 案 | 不採用の理由 |
|----|------------|
| isolation ランタイムが発行した worktree ID / path との照合 | ランタイムは作成パスをホストへ返さず、照合材料が存在しない |
| 状態ファイル記録済みパスを保護する消極的レジストリ | 別イシューの Implement が `worktreePath` を返す前＝未登録の窓を塞げない |
| エージェント起動前後の `git worktree list` 差分 | 並列の worktree 作成と競合して一意に定まらず、誤削除に倒れる |
| ホスト発行 nonce をエージェントに cwd へマーカーとして書かせ、ラン終了時に照合して回収する | nonce は未信頼データを処理するエージェント自身へ開示されるため所持証明にならず、インジェクションを受けたエージェントが別の clean worktree に nonce を書けば、未登録の worktree を全ゲート通過で削除できてしまう。nonce による所持証明は採らない |
