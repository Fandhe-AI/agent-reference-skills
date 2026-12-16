# maxBaseMerges・maxFixes・baseRedGate・repo・agentCallLimit・rate limit 系

本書は [args-reference.md](../args-reference.md)（索引）から分けた主題別ファイル。`maxBaseMerges`・`maxFixes`・`baseRedGate`・`observeRetryWaitSeconds`・`repo`・`agentCallLimit`・`rateLimitCoreMin` / `rateLimitGraphqlMin` / `rateLimitMaxWaitSeconds`を置く。他のファイルの節を指すときはファイル名と節名で書く。

## `maxBaseMerges`

- 必須: 任意
- 既定: `3`

**`args.repo` が未指定のランでは値によらず base 取り込みは起動しない**（`args.repo` の形式不正は起動時にエラーで停止しラン自体が始まらない。`repo` 行参照）。PR が base とコンフリクト（`mergeable: CONFLICTING`。monitor の `conflicting` 経路、または merge-exec の `not-mergeable` 写像のいずれか）した際に、fix 予算（`fixCount`）を消費せず自動起動する base 取り込み専用エージェント（`baseMergePrompt`。routing 照合・fetch・merge・push の検証は `scripts/base-merge.sh` が行い、エージェントは 1 コマンドを実行して結果を転記する）の回数上限（0〜10 の整数）。`monitorsLeft` と独立の第 2 の停止性ガードとして機能する。上限到達時は `blocked` / `blockedReason: "quality"` で終端する（halt 非カウント。fixCount 上限到達時の needs-fix と異なり、上限到達後も human が PR ブランチへ直接 base を取り込んで push すればコンフリクトが解消し、次回 monitor は `conflicting` を返さずこの分岐自体を再度通らないため `unrecoverable` は使わない。blocked 終端後の再実行は monitoring として直接再開する — Recover / PR Create フェーズは通らない。baseMergeCount は上限到達値のまま引き継がれるため、上限到達後の解消には人間が PR ブランチへ base を直接取り込んで push する必要がある）。`0` は自動 base 取り込みを無効化し、コンフリクト検出時点で即 `blocked` にする明示オプトアウト（この場合も `blockedReason: "quality"`）。**負値・非整数・小数はエラーで停止**（マージゲート入力と同じ厳格さ）

## `maxFixes`

- 必須: 任意
- 既定: `6`

Review と Merge の fix の合計回数（`fixCount`）の上限（1〜20 の整数。範囲外・整数以外は起動時にエラーで停止）。監視の回数の上限は `max(7, maxFixes + 1)`。上限に届いた PR は分類 `fix-budget-exhausted` で状態ファイルの `strandedKind` と返却値 `strandedPrs` に載る。monitoring 再開時は保存済みの `fixCount` を（上限で切り詰めずに）引き継ぐので、上限に届いて `blocked`（未解決スレッドが残っていた `unresolved-comments` 起点）で止まった PR を続けるには値を上げて再実行する（上限を下げて再開してから戻しても、消費済みの回数は戻らない）。`needs-fix`（CI の失敗）で上限に届いた PR は `failed` で終端し、`isActiveMonitoring` の対象（`monitoring` / `blocked`）外のため、値を上げても監視は再開しない。再実行は Recover から始まり、既存の open PR を再利用して `fixCount` は 0 から数え直す（先に人が PR を直すのが基本。`../recovery/residual-and-stranded.md` の `fix-budget-exhausted` の行）。

## `baseRedGate`

- 必須: 任意
- 既定: `false`（opt-in）

base 側の失敗のゲート（既定は無効の opt-in）。`true` のときだけ働き、未指定・`false` では観測・新規着手の控え・状態ファイルの読み戻し・再観測を行わない。monitor が needs-fix で失敗したチェックを申告したとき、fix の前に `observe-pr.sh --mode failed-checks` の署名済み封筒で、PR の HEAD で不合格のチェック名と、その名前の base ブランチの最新コミットでの結論を取り直し、base の最新コミットでも不合格のチェックがあるときだけ fix を起動せず `blocked`（分類 `base-red`）で止め、実装の新規着手を控える。名前が同じだけでは止めない。控えを解くのは base の最新コミットでの成功の観測だけ（PR の CI の通過では解かない）で、再観測はマージ成功・CI の通過の合図（ラン開始時の観測を含めて最大 6 回）と実行中が 0 になる直前の 1 回で、1 回の再観測は base にある名前すべての結論を 1 回で取り、控えている名前を件数に依らず全部判定する。`args.aggregateChecks` に宣言した集約チェックは名前で除く（path・sha の照合は G0 の役割）。**限界**: push で CI が起動しないリポジトリや `paths` フィルタで base の最新コミットに該当チェックが走らなかった場合は証拠を得られず、ほぼ働かない（許容した限界）。boolean 以外はエラーで停止。設計は `../automerge-design/rescue-and-stranded.md` の「base 側の失敗のゲート」。

## `observeRetryWaitSeconds`

- 必須: 任意
- 既定: `60`

監視エージェントが観測の失敗（gh の取得失敗）だけを理由に `blocked` / `quality` を返したとき（`observeFailed: true`、または手順 2 の checks 封筒の取得失敗）、監視し直す前に待つ秒数（0〜600 の整数。範囲外・整数以外は起動時にエラーで停止）。監視し直すのは 2 回までで、監視の回数は消費しない。上限に届いたら従来どおり `blocked` で終え、分類 `observe-failed` を返す。

## `repo`

- 必須: 任意（`maxBaseMerges > 0` で base 取り込みを使うなら実質必須）
- 既定: 未指定（`""`）

対象リポジトリの `owner/repo`（例: `"Fandhe-AI/agent-cli-skills"`）。`scripts/base-merge.sh` の worktree routing ガード（`--repo`。pr-create / fix の `pr-push.sh`（`--mode prepare` / `push` / `pr` の 3 モード）と、観測スクリプト `observe-pr.sh`（gh 呼び出しを `-R` 付きにする）にも同じ値を渡す。origin の fetch URL と push 先 URL の全行が、host github.com で owner/repo がこの値と大文字小文字を区別せず完全一致、かつ `gh pr view` の number と headRefName が一致すること）が期待する owner/repo（`expectedRepo`）として使う、人間が明示するホスト側入力。**エージェントの自己申告値（外部チェック観測エージェント等）は一切使わない**（自己申告値を信頼境界に使うと誤配置 worktree からの別リポジトリへの push を防げない）。未指定は `expectedRepo` を空文字のまま確定し、base 取り込み（`baseMergePrompt` の起動）を行わず conflicting は即 `blocked` / `blockedReason: "quality"` で終端する（fail-closed。実装・push 前 Review・PR 作成・CI 監視は値によらず自動で進む）。**形式不正（`isValidRepoSlug` の owner/repo 形式を通らない値）は起動時にエラーで停止**（マージゲート入力と同じ厳格さ。誤記を黙って未指定へ読み替えるとガードが静かに弱まるため）

メイン作業ディレクトリ（隔離なし）で動く gh（plan・close・recover・prereq:probe・pr-bind / merged-probe / merge-verify・merge-exec・merge・low-comment・notify-blocked）は、`args.repo`（無ければツリー取得の封筒の repo）へ `--repo` / `-R` / `repos/<repo>/…` で束縛する。カレントの `{owner}/{repo}` の解決には頼らない（Issue #1236）。例外は 2 つ: `gh pr merge` の形（ガードが完全一致で照合し、`--match-head-commit` が sha に束縛する）と、worktree の routing ガードの `gh issue view`（worktree が想定のリポジトリかをカレントの解決で確かめるのが役目）。

隔離 worktree はカレントの checkout から切られるため、`args.repo` がカレントと違う通常ランは成立しない。そこで `args.repo` を指定したランは、着手の前に `detect:cwd-repo`（`repo-scan.sh --mode cwd-repo`）でカレントのリポジトリ（`gh repo view`）と照合し、`dryRun` 以外で一致しなければ `cwd-repo-mismatch`、判定できなければ `cwd-repo-unverified` で停止する（返却は `../report-format.md`）。対処は `args.repo` の checkout から起動し直すこと。照合は `gh repo view` の解決先（`GH_REPO`・`gh repo set-default` を含む）と checkout の `origin` の fetch・push の全 URL の両方が `args.repo` と一致したときだけ一致と読む（範囲と保証しないこと: `../script-trust-scripts.md` の `repo-scan.sh` の行）。`dryRun` は束縛済みの読み取りだけなので止めず、返却の `cwdRepoCheck` に結果を載せる。

## `agentCallLimit`

- 必須: 任意
- 既定: `1000`

1 ランのエージェント呼び出し数の予算の基準値（81〜1000 の整数。`securityReview` 有効時は下限が 83 になる。Issue #592）。**新規着手・monitoring 再開を止める判断に使うランタイム上限の想定値**で、呼び出しそのものは止めない（開始処理・終了処理・実行中の issue は値を超えても続行する。実行中の issue の途中で止めると半端な状態を作るため。ハードキャップはランタイムが持つ）。ランタイムは 1 ランあたり 1,000 エージェントで打ち切り、打ち切りは `completed` として返るため、予算を持たないと PR 作成直後の未監視のままランが終わる。そこで、新規着手（および monitoring 再開）の前に「残り呼び出し数 ≥ 実行中の件数 × 30 + 候補の目安（実装 30・monitoring 再開 12・verify-close 6）+ 終了処理の予備（20 + 未完了ノード数 ÷ 100 の切り上げ。このランで最初に着手する 1 件〔まだ 1 件も着手しておらず実行中も 0〕には切り上げの項を課さない前進保証）」を確認し、満たさなければ着手せず実行中の issue の完了を優先する（実行中が減れば再び着手する）。見送ったノードは `not-started`（note に予算不足）として返る（note は保留した時点の事実を報告する。下記）。使用数が値を超えた最初の 1 回だけ警告ログを出し、返却値 `agentBudget.reached` が `true` になる。根拠と目安の内訳は references/agent-call-budget/limit-and-exhaustion.md・references/agent-call-budget/counting-and-stop.md。**下限〔開始処理 30 + 終了処理の予備 20 + 1 issue の目安 30 + 1 = 81。`securityReview` 有効時は 1 issue の目安が 2 増えて 83〕未満・1,000 を超える値・非整数はエラーで停止**（開始処理だけで使い切る値は矛盾するため受理しない）。開始処理の 30 は固定の見積りで、依存宣言のチャンク数が多い大きなツリーでは実際の使用量が上回る。このランで 1 件も着手せず、予算だけが理由で保留したノードがあるときは、ランの終了時点で**予算枯渇による停滞**（返却値 `agentBudget.starved: true`）と判定する（着手の可否は monitoring 再開の worktree ゲートやラン中の前提解消などループ中にしか分からないため、起動時には断定しない）。保留ノードの note（状態ファイルに保存される blocked の note を含む）は、次ランの挙動を予測せず、**保留した時点の事実**だけを書く: 「予算不足で保留（保留時の使用 u/L、必要量 r。このランの着手 k 件）。保留した時点では `args.agentCallLimit` が N 以上なら予算検査を通った（次ランの必要量は、開始処理・先に着手するノード・ゲート実測で変わる）」。N = 保留時の使用量 + 保留時の必要量（ゲートが実際に使ったしきい値。上乗せしない）。N が 1,000 を超えるときは「（指定できる上限 1000 を超える）」という事実だけを添え、分割は案内しない（保留は `used + required > limit` でしか起きないので、既定の上限 1000 では N が常に 1,000 を超える）。返却値 `agentBudget.stoppedDispatchAt`（最初に保留した時点の使用数）と `held[].used`（そのノードを最後に保留と判定した時点の使用数）は別の時点の値で、後者が大きくなり得る。返却値 `agentBudget.held` は予算で保留した全ノード（他の停止理由と併存するものも含む）の観測値 `{ issue, kind, resume, used, required, chunks, needed, budgetOnly }` を issue 番号の昇順で返す（プログラムから読むなら `held`、人が読むなら note）。`agentBudget.neededLimit` は `held` のうち `budgetOnly` なものの `needed` の最小値（着手の有無に関わらず、無ければ `null`。1,000 を超え得て、そのまま `agentCallLimit` に渡せる値とは限らない）、`starved` は着手 0 件でそのようなノードがあるとき。未着手・monitoring 再開の note は、成立している停止理由をすべて優先順（halt → 新規着手抑止〔残置 worktree 上限等〕→ 前提 → 再開ゲート → 予算）に並べる。前提は、まだ決着していないもの（「前提 #A が未完了のため待機」）と、既に失敗・ブロックとして記録されたもの（「前提 #B は完了していない（失敗・ブロックとして記録済み）」）を分けて書く。予算の断片は単独でも他の理由との併記でも同じ文言（他の理由が残るノードは `starved` / `neededLimit` の対象に数えず、`held` では `budgetOnly: false`。詳細は references/agent-call-budget/limit-and-exhaustion.md の「終了時の note の停止理由」）

## `rateLimitCoreMin` / `rateLimitGraphqlMin` / `rateLimitMaxWaitSeconds`

- 必須: 任意
- 既定: `500` / `500` / `3600`

API 残量ゲート（Issue #1022）。REST の core と GraphQL の残量を、ラン開始時・新規着手と monitoring 再開の前（dispatch の周回ごとに 1 回まで）・ラン終了時に読む（`gh api rate_limit`。core 枠は消費しない）。

- `rateLimitCoreMin` / `rateLimitGraphqlMin`: 軸ごとの残量の下限（0〜100000 の整数）。下回ると新規着手と monitoring 再開を保留する。実行中ノードの完了は優先し、実行中がある間は待たない。`0` でその軸のゲートを無効にする（残量の記録は続ける）。既定 500 の妥当性とラン開始時の取得の消費は [api-rate-limit.md](../api-rate-limit.md) の「ラン開始時の取得の消費」節。
- `rateLimitMaxWaitSeconds`: 実行中が 0 のときの復帰待ちに、1 ランで使える**合計**秒数（0〜14400 の整数）。1 回の待ちは「復帰までの秒 + 5 秒・下限 30 秒」で、1 ランで 8 回まで。超えるなら待たずに新規着手を止め、返却値 `apiRate.stopped` と未着手の note に理由・残量・下限・再開可能時刻を返す。`0` は待たずに即停止。
- 範囲外・非整数・文字列は**起動時エラーで停止**する（エージェントを 1 回も呼ばない）。
- 待ちは `fixCount`・`monitorsLeft`・連続失敗・依存宣言の attempt などの再試行の回数に数えない。
- 残量の読み取り自体が失敗したときは止めずに続行し（fail-open）、連続 2 回失敗したらそのランの測定を止める。`dryRun: true` では測定しない。
- 返却値 `apiRate` の読み方と、並行ラン数の見積り方は [api-rate-limit.md](../api-rate-limit.md)。
