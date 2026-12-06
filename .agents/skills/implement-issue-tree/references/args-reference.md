# 引数の詳細

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

SKILL.md「引数」表のうち説明が長い行の全文を置く。表には要約とここへのリンクだけを残している。本文は表から移したままで、`references/…` のパス・「後述」「前述」・「`repo` 行」「`maxResidualWorktrees` 行」などは SKILL.md（引数表）から見た表現である（「行」は本書の同名の節に当たる）。

## `maxResidualWorktrees`

- 必須: 任意
- 既定: `100`

残置 worktree 総数の上限（DoS 防止ゲートの件数軸。バイト軸 `maxResidualWorktreeBytes` と独立に併用され、判定は OR＝どちらか一方でも超過すれば新規着手を止める）。ラン開始時に横断スキャンで観測した worktree の**物理総数**（メイン worktree のみ除外。状態ファイル追跡済み＝使用中の worktree も数える。使用中かどうかはディスク消費を変えないため）がこの値を**超過**（`>`）していたら、ディスク枯渇を防ぐため**新規イシューの着手を停止**する（fail-closed。既に走行中のイシュー・monitoring の継続は停止しない）。dispatch ループは新規着手の直前に毎回「開始時観測 + 本ラン積み増し（`ephemeralWorktrees.length`。implement / review / pr-create / fix-routing-error の新規作成台帳）」を再評価し、本ランの積み増しで上限を超えた時点でも以降の新規着手を停止する（バイト軸にも同種の途中経過再評価があるが、算出方法が異なるため後述）。さらに並列投入済みでまだ記録に到達していないタスク分を見込み、新規着手 1 件あたり最大で `EPHEMERAL_KIND_MAX` テーブルの合計（implement ×1 + review ×3 + pr-create ×1 + fix-routing-error ×1 = 6 件が基本。`args.securityReview` を有効にしたランは security-review ×3、base 取り込みは `maxBaseMerges` 件がさらに加わる）、monitoring 再開 1 件あたり最大 1 件（fix-routing-error 分）を予約計上し、「実測 + 予約 + 着手候補分」が上限を超える投入を止める。**monitoring 再開自体もこの予約込み判定の対象**（ただし `item.kind === 'implement'` の再開に限る。verify-close ノードとして到達した再開は `runVerifyClose` が Merge ループへ入らず fix-routing-error を積み増さないため予約 0 で対象外）であり、開始前に同じ projected 判定を適用して超過が見込まれる場合は当該イシューの再開をこの周回に限り defer する（恒久停止はしない。次周回・次回実行で予約解放後に再評価。monitoring 再開自身の開始を無条件で許可すると、monitoring 項目を順次再開し続けるだけで上限を無視して残置数を際限なく増やせるため）。予約起因の超過見込みは今周回の投入見送り（defer）に留め、予約が解放されれば再開する。実測超過は恒久停止する（ただしこの恒久停止＝`newStartSuppressed` は monitoring 再開の開始自体は妨げない設計を維持しており、上記の monitoring 再開専用 defer とは独立したゲート）。ラン開始時の横断スキャン自体が失敗した場合も、いずれかの軸が有効（`maxResidualWorktrees > 0 || maxResidualWorktreeBytes > 0`）なら残置総数を確認できないとみなして新規着手を停止する（fail-closed。両軸とも `0` 指定時のみ観測失敗でも続行。観測失敗時（`residualObserved === false`）も monitoring 再開（`item.kind === 'implement'` の再開に限る）は fail-closed で defer する — 観測できない状態での worktree 積み増しを許す fail-open を避けるため、`monitoringResumeGateDeferred` へ理由を記録してこの周回の再開を見送る（恒久停止ではない。次周回・次回実行で再評価する））。スキャン一覧が非空でも、独立取得したレコード総数との件数照合に不一致（転記の一部脱落の疑い）があれば同様に観測失敗として停止する。使い捨て worktree は削除しない設計（references/recovery.md の「worktree の自動削除」節）のため、この上限超過時は `git worktree list` で確認し不要な worktree を `git worktree remove` で**手動削除**してから再実行する。`0` は「この件数軸のみ上限なし（チェック無効）」の明示オプトアウト（バイト軸の fail-closed には影響しない）。**負値・非整数はエラーで停止**（マージゲート入力と同じ厳格さ。誤記を黙って読み替えない）。既定値は 100（1 イシュー消化あたり 4〜6 件積み増されるため、20 では 1 ラン 3 件着手で頭打ちになる。linked worktree は object store を共有し working tree 分のみディスク消費のため 100 件でも過大ではないが、根拠は 1 リポジトリのみの実測〔≈ 3.4 MB/件〕であり、配布先ごとに追跡ファイル量が異なるため、リポジトリ非依存の絶対閾値として `maxResidualWorktreeBytes` を必ず併用する）。**ただし `maxResidualWorktreeBytes: 0` でバイト軸を明示オプトアウトし、かつ本引数を未指定のままにした場合はこの補強が働かないため、既定値を安全側の `LEGACY_DEFAULT_MAX_RESIDUAL_WORKTREES`（20）へ自動的に引き下げる**（`parseMaxResidualWorktrees` の `bytesAxisDisabled` 引数。件数軸だけを緩和した既定値を、リポジトリ非依存の絶対閾値という補強なしに残さない）。利用者が本引数へ明示的に値を指定した場合はこのフォールバックの対象外（指定値をそのまま使う）

## `maxResidualWorktreeBytes`

- 必須: 任意
- 既定: `53687091200`（50 GiB）

残置 worktree ディスク使用量の上限（DoS 防止ゲートのバイト軸。バイト単位。件数軸 `maxResidualWorktrees` と独立に検証・無効化でき、判定は OR）。**ラン開始時のみの観測ではない**。ラン開始時に、残置パス一覧全件へ `du -sk` を実行して KiB を単純合計する観測に加え、共有 `.git` object store を除いたメイン worktree の working tree 相当サイズ（`measureMainWorktreeContentBytes`）を新規 1 worktree あたりの安全側予約 `perWorktreeByteReserve` として確定する（素の `du` 値は object store 全量を含み過大予約になるため除外する）。件数軸の「本ラン積み増し再評価」「予約計上」と同じ形で、`perWorktreeByteReserve × (台帳件数 − 直近基準確定時点の台帳件数)` の projection をラン中の新規着手・monitoring 再開の両方の直前に毎回再評価し、超過見込みで新規着手を止める（`projectResidualBytes`。基準確定時点までの積み増しは実測基準値に既に含まれているため、そこを差し引かないと二重計上になる）。**さらに** `perWorktreeByteReserve` は開始時に確定する下限 floor 値であり、ビルド成果物等で 1 worktree が floor を超えて成長した場合 projection だけでは過小評価し得るため、使い捨て worktree 台帳が `BYTE_REMEASURE_LEDGER_INTERVAL`（3 件）積み増されるごとに残置パス一覧＋台帳パスの合計を実際に `du` し直し（`remeasureResidualBytesIfDue`）、実測が上限を超えていれば独立に新規着手を止める。**加えて、新規着手（implement）の直前には台帳増分ゲートを介さず必ず実測し直す**（`remeasureResidualBytesNow`。台帳が 3 件増えない間も実行中 worktree はビルド成果物等で成長し得るため、台帳増分だけを契機にすると容量超過後の着手を止められない fail-open が残るため。測定コストは「同一 dispatch 周回内は 1 回」の間引きで有界化する）。**この実測し直しは以後の projection の基準（`residualBytesAtStart`・台帳オフセット `byteBaselineLedgerCount`）を同一代入で更新する**（実測結果を上限超過の即時判定にのみ使って破棄すると、以後の判定が古い基準のまま容量超過の新規着手を許す fail-open になる）。合計（直近の実測基準・projection・実測し直しのいずれか）が上限を**超過**していたら新規イシューの着手を停止する（fail-closed。既に走行中のイシュー・monitoring の継続は停止しない。件数軸で既に停止済みの場合は追加の抑止はせず観測値のみログへ記録する）。測定不能（`du` が 1 件でも失敗・非0終了・許可文字集合外のパス混入）は 0 で補わず観測失敗として扱い、この軸が有効なら新規着手を停止する（`countResidualWorktrees` の「検証不可」計上と同じ fail-closed の理由。実測し直しの失敗も projection へフォールバックせず新規着手を停止する。存在しないパス〔並行 cleanup による削除〕のみ 0 として許容し、`du` 自体の実エラーのみ測定失敗とする）。**エージェントの `worktreePath` 省略・空文字で台帳に未検証エントリが生じた場合は、この時点で `git worktree list --porcelain` の物理一覧（メイン除く全件・独立レコードカウントとの件数照合付き）へフォールバックして実測を継続し、フォールバックも失敗した場合（一覧取得不成立・件数不一致・パス検証不可）のみ fail-closed で新規着手を停止する**（`buildPhysicalByteMeasureTargets`。review / pr-create / fix 系 worktree は隔離 worktree 内で detach するため branch 照合による帰属特定ができず、フォールバックは測定専用（削除経路へは流さない）で物理一覧を丸ごと差し替える）。ラン開始時観測が失敗したまま（`residualBytesObserved === false`）の場合は、monitoring 再開の projected 判定（前述の `item.kind === 'implement'` 限定の projection）自体も件数軸と同じ fail-closed 方針で defer し、観測が回復するまでそのランの monitoring 再開全体を待機させる（観測不能のまま fix-routing-error worktree の新規作成を許すと容量を確認できないまま超過し得るため）。`0` は「このバイト軸のみ上限なし（チェック無効）」の明示オプトアウト（件数軸の fail-closed には影響しない。件数軸の既定値フォールバックについては `maxResidualWorktrees` 行を参照）。**負値・非整数はエラーで停止**。既定 50 GiB はビルド成果物の大きいリポジトリでも誤停止しない水準として選んだ値で、配布先リポジトリのファイル量に依存しない絶対閾値として件数軸既定値 100 の妥当性を補強する。**残置サイズの合計上限とは独立に、実ディスクの空き容量そのものも新規着手・monitoring 再開の直前に毎回検証し直す**（`measureFreeDiskKib` / `remeasureFreeDiskNow`。残置合計サイズが上限（既定 50 GiB）未満でも、実ディスクの空き容量自体はそれよりずっと小さいことがあり得るため〔例: 残置 8 GiB・実空き 4 GiB の導入先では、残置サイズだけを見るゲートは 50 GiB に達するまで新規着手を止めない〕、`df -Pk` でメイン worktree が属するファイルシステムの実空き容量を測定する。**ラン開始時 1 回だけの測定では以後の消費を反映できない**ため、バイト軸の `remeasureResidualBytesNow` と同じ「新規着手・monitoring 再開の直前に必ず実測し直す（間引きは同一 dispatch 周回内 1 回）」設計を踏襲する。判定に使う必要バイト数は**単一 worktree 分の予約とだけ比較しない**（実行中タスクの未消費予約・投入済み候補自身の予約を合算していないと過小評価になる）。`projectFreeDiskReserveBytes` が「実行中タスクの残余予約（`reservedUnits`。件数軸・バイト軸 (b) と同じ「最大増分 − 記録済み数」の計算をそのまま再利用）＋着手候補自身の最大増分（`extraReserveUnits`）」の合計に **1 worktree あたりの生の容量見積り（`rawPerWorktreeByteReserve`）** を掛けて必要バイト数を算出し、実測空き容量がこれを下回れば抑止する。バイト軸の `perWorktreeByteReserve`（`clampPerWorktreeByteReserve` で容量上限に対する予算配分としてクランプ済みの値）はここでは使わない — クランプ後の値は実際の 1 worktree サイズより小さくなり得るため、実ディスクの物理的な枯渇判定に使うと危険側を見逃す。件数軸・バイト軸と同じ OR 評価＝いずれか一方でも危険側なら抑止する。測定不能時も 0 で補わず、また古い実測値をそのまま流用せず観測失敗として新規着手を停止する（fail-closed）。大容量環境や `parallel` を大きく設定する環境では、実行中タスクの投入済み予約（`reservedUnits`）の合算により必要バイト数が大きくなる（例: raw ~8 GiB × 予約合計 9 件 = 72 GiB）。ラン開始時（`reservedUnits: 0`）の停止は着手候補自身の予約のみで必要量が決まり、`args.parallel` を下げても `maxResidualWorktreeBytes` を変更してもこの必要量は減らない（`maxResidualWorktreeBytes` は残置サイズ合計の上限であり本ゲートとは独立）ため、実ディスクの空き容量を確保する（メイン worktree の gitignored なビルド成果物・依存関係の削除を含む）ことでのみ解消できる。ラン中（`reservedUnits > 0`）の停止は投入済み予約の合算が要因になり得るため、空き容量確保に加え `args.parallel` を下げることも有効）。**`rawPerWorktreeByteReserve` の更新（実測 du 由来の予約見積り再算出）が未解決 implement パス・implement 限定 du 失敗のいずれかで失敗しても、全件測定（`du` の kib）自体が成功していれば `reserveStale: true` を返すのみで `failed: true` にはしない**（`failed: true` にすると、既に容量超過を確定済みでも verify-close を止める全 kind latch へ到達しない cap latch 省略を招くため、容量超過判定・全 kind latch は全件測定成功直後に先出しで確定する）。**ただし monitoring 再開の defer 判定は別**: `reserveStale` のまま古い予約見積りで monitoring 再開を進めると再開が作る worktree の見積りが過小評価され容量枯渇を許し得るため、monitoring 再開の defer 判定は `failed || exceeded || reserveStale` の OR とし `reserveStale` も defer を発火させる（当該周回のみの一過性の待機で、次回の予約更新が成功すれば再評価される）。**`df` 実測時点から新規着手・monitoring 再開の判定直前までの間に並行タスクが worktree を記録した分（台帳増分）も、`projectFreeDiskReserveBytes` の未測定予約として加算する**（df の実測値と台帳増分は独立に古びるため、実測直後に確定した空き容量をそのまま使い回すと、その間の消費が予約にも実測空き容量にも反映されない） 測定の `count` が対象件数と一致しない結果（転記失敗）・agent 例外・出力欠落や必須フィールド欠落は一過性のエージェント失敗とみなし、別エージェントで合算最大 2 回再測定する（再測定も失敗した場合に限り fail-closed で新規着手を止める。`count` 一致で `err>0` の du 実失敗は再測定しない。Issue #566）。**測定そのもの（`du -sk` の全件合算・`df -Pk`）は `scripts/measure-residual-bytes.sh`・`scripts/measure-free-disk.sh` が行い**（Issue #603。`args.skillDir` が必要）、エージェントは `run-verified.sh` 経由のコマンドを 1 回実行して標準出力の 1 行 JSON（`nonce`・`payload`・`sha256`）を転記するだけにする。ホストは `nonce` と `sha256`、および測定した入力の SHA-256（`payload.inputSha256`。ホストが送ったパス列から再計算）を照合し、欠落・不正・不一致は上と同じ転記失敗として再測定する。この測定値は新規着手の抑止にだけ使い、マージ判定には使わない（references/script-trust-model.md）**実ディスク空き容量の必要量は予約を種別で分ける**（Issue #691）: ビルドする worktree（implement・fix-terminal・pr-create。pr-create は base とのコンフリクト解消時にビルド・テストを実行するため opt-in テストの有無によらず）は `rawPerWorktreeByteReserve`、ビルドしない worktree（review・security-review・base-merge）はラン開始時の残置実測平均（無ければメイン worktree の内容）を単価にする。monitoring 再開から起動する fix も fix-terminal 枠をビルドあり、base-merge 枠をチェックアウト単価で数える（`raw` を超えない。不明なら `raw` に戻り分割前と同じ式）。fix 実行中は旧 implement と新 fix の worktree が一時的に並ぶが、毎回の `df` 実測と高水位の引き上げで補う

## `maxBaseMerges`

- 必須: 任意
- 既定: `3`

**`args.repo` が未指定のランでは値によらず base 取り込みは起動しない**（`args.repo` の形式不正は起動時にエラーで停止しラン自体が始まらない。`repo` 行参照）。PR が base とコンフリクト（`mergeable: CONFLICTING`。monitor の `conflicting` 経路、または merge-exec の `not-mergeable` 写像のいずれか）した際に、fix 予算（`fixCount`）を消費せず自動起動する base 取り込み専用エージェント（`baseMergePrompt`。routing 照合・fetch・merge・push の検証は `scripts/base-merge.sh` が行い、エージェントは 1 コマンドを実行して結果を転記する）の回数上限（0〜10 の整数）。`monitorsLeft` と独立の第 2 の停止性ガードとして機能する。上限到達時は `blocked` / `blockedReason: "quality"` で終端する（halt 非カウント。fixCount 上限到達時の needs-fix と異なり、上限到達後も human が PR ブランチへ直接 base を取り込んで push すればコンフリクトが解消し、次回 monitor は `conflicting` を返さずこの分岐自体を再度通らないため `unrecoverable` は使わない。blocked 終端後の再実行は monitoring として直接再開する — Recover / PR Create フェーズは通らない。baseMergeCount は上限到達値のまま引き継がれるため、上限到達後の解消には人間が PR ブランチへ base を直接取り込んで push する必要がある）。`0` は自動 base 取り込みを無効化し、コンフリクト検出時点で即 `blocked` にする明示オプトアウト（この場合も `blockedReason: "quality"`）。**負値・非整数・小数はエラーで停止**（マージゲート入力と同じ厳格さ）

## `maxFixes`

- 必須: 任意
- 既定: `6`

Review と Merge の fix の合計回数（`fixCount`）の上限（1〜20 の整数。範囲外・整数以外は起動時にエラーで停止）。監視の回数の上限は `max(7, maxFixes + 1)`。上限に届いた PR は分類 `fix-budget-exhausted` で状態ファイルの `strandedKind` と返却値 `strandedPrs` に載る。monitoring 再開時は保存済みの `fixCount` を（上限で切り詰めずに）引き継ぐので、上限に届いて `blocked`（未解決スレッドが残っていた `unresolved-comments` 起点）で止まった PR を続けるには値を上げて再実行する（上限を下げて再開してから戻しても、消費済みの回数は戻らない）。`needs-fix`（CI の失敗）で上限に届いた PR は `failed` で終端し、`isActiveMonitoring` の対象（`monitoring` / `blocked`）外のため、値を上げても監視は再開しない。再実行は Recover から始まり、既存の open PR を再利用して `fixCount` は 0 から数え直す（先に人が PR を直すのが基本。`recovery.md` の `fix-budget-exhausted` の行）。

## `baseRedGate`

- 必須: 任意
- 既定: `false`（opt-in）

base 側の失敗のゲート。名前の一致だけで判定する限界があり、#1113 で base 上の失敗の証拠による判定へ設計し直す予定のため、既定は無効。`true` のときだけ働き、未指定・`false` では観測・集計・新規着手の控え・状態ファイルの読み戻しを行わない。monitor が needs-fix で失敗したチェックを申告したとき、fix の前に `observe-pr.sh --mode failed-checks` の署名済み封筒で不合格のチェック名を取り直し、同じランで同じ名前が 2 件以上の PR で落ちていたら fix を起動せず `blocked`（分類 `base-red`）で止め、実装の新規着手を控える。PR の CI が通った（monitor の `ready`）時点で、その PR だけを集計から外す（控えは、控えの対象のチェックで落ちていた PR が通ったときだけ解く）。無関係な PR が同じ名前のチェックをそれぞれの変更で同時に落とした場合も一致するので、誤検知が続くなら `false`（または未指定）に戻す。boolean 以外はエラーで停止。設計は `automerge-design.md` の「base 側の失敗のゲート」。

## `observeRetryWaitSeconds`

- 必須: 任意
- 既定: `60`

監視エージェントが観測の失敗（gh の取得失敗）だけを理由に `blocked` / `quality` を返したとき（`observeFailed: true`、または手順 2 の checks 封筒の取得失敗）、監視し直す前に待つ秒数（0〜600 の整数。範囲外・整数以外は起動時にエラーで停止）。監視し直すのは 2 回までで、監視の回数は消費しない。上限に届いたら従来どおり `blocked` で終え、分類 `observe-failed` を返す。

## `repo`

- 必須: 任意（`maxBaseMerges > 0` で base 取り込みを使うなら実質必須）
- 既定: 未指定（`""`）

対象リポジトリの `owner/repo`（例: `"Fandhe-AI/agent-cli-skills"`）。`scripts/base-merge.sh` の worktree routing ガード（`--repo`。pr-create / fix の `pr-push.sh`（`--mode prepare` / `push` / `pr` の 3 モード）と、観測スクリプト `observe-pr.sh`（gh 呼び出しを `-R` 付きにする）にも同じ値を渡す。origin の fetch URL と push 先 URL の全行が、host github.com で owner/repo がこの値と大文字小文字を区別せず完全一致、かつ `gh pr view` の number と headRefName が一致すること）が期待する owner/repo（`expectedRepo`）として使う、人間が明示するホスト側入力。**エージェントの自己申告値（外部チェック観測エージェント等）は一切使わない**（自己申告値を信頼境界に使うと誤配置 worktree からの別リポジトリへの push を防げない）。未指定は `expectedRepo` を空文字のまま確定し、base 取り込み（`baseMergePrompt` の起動）を行わず conflicting は即 `blocked` / `blockedReason: "quality"` で終端する（fail-closed。実装・push 前 Review・PR 作成・CI 監視は値によらず自動で進む）。**形式不正（`isValidRepoSlug` の owner/repo 形式を通らない値）は起動時にエラーで停止**（マージゲート入力と同じ厳格さ。誤記を黙って未指定へ読み替えるとガードが静かに弱まるため）

## `agentCallLimit`

- 必須: 任意
- 既定: `1000`

1 ランのエージェント呼び出し数の予算の基準値（81〜1000 の整数。`securityReview` 有効時は下限が 83 になる。Issue #592）。**新規着手・monitoring 再開を止める判断に使うランタイム上限の想定値**で、呼び出しそのものは止めない（開始処理・終了処理・実行中の issue は値を超えても続行する。実行中の issue の途中で止めると半端な状態を作るため。ハードキャップはランタイムが持つ）。ランタイムは 1 ランあたり 1,000 エージェントで打ち切り、打ち切りは `completed` として返るため、予算を持たないと PR 作成直後の未監視のままランが終わる。そこで、新規着手（および monitoring 再開）の前に「残り呼び出し数 ≥ 実行中の件数 × 30 + 候補の目安（実装 30・monitoring 再開 12・verify-close 6）+ 終了処理の予備（20 + 未完了ノード数 ÷ 100 の切り上げ。このランで最初に着手する 1 件〔まだ 1 件も着手しておらず実行中も 0〕には切り上げの項を課さない前進保証）」を確認し、満たさなければ着手せず実行中の issue の完了を優先する（実行中が減れば再び着手する）。見送ったノードは `not-started`（note に予算不足）として返る（note は保留した時点の事実を報告する。下記）。使用数が値を超えた最初の 1 回だけ警告ログを出し、返却値 `agentBudget.reached` が `true` になる。根拠と目安の内訳は references/agent-call-budget.md。**下限〔開始処理 30 + 終了処理の予備 20 + 1 issue の目安 30 + 1 = 81。`securityReview` 有効時は 1 issue の目安が 2 増えて 83〕未満・1,000 を超える値・非整数はエラーで停止**（開始処理だけで使い切る値は矛盾するため受理しない）。開始処理の 30 は固定の見積りで、依存宣言のチャンク数が多い大きなツリーでは実際の使用量が上回る。このランで 1 件も着手せず、予算だけが理由で保留したノードがあるときは、ランの終了時点で**予算枯渇による停滞**（返却値 `agentBudget.starved: true`）と判定する（着手の可否は monitoring 再開の worktree ゲートやラン中の前提解消などループ中にしか分からないため、起動時には断定しない）。保留ノードの note（状態ファイルに保存される blocked の note を含む）は、次ランの挙動を予測せず、**保留した時点の事実**だけを書く: 「予算不足で保留（保留時の使用 u/L、必要量 r。このランの着手 k 件）。保留した時点では `args.agentCallLimit` が N 以上なら予算検査を通った（次ランの必要量は、開始処理・先に着手するノード・ゲート実測で変わる）」。N = 保留時の使用量 + 保留時の必要量（ゲートが実際に使ったしきい値。上乗せしない）。N が 1,000 を超えるときは「（指定できる上限 1000 を超える）」という事実だけを添え、分割は案内しない（保留は `used + required > limit` でしか起きないので、既定の上限 1000 では N が常に 1,000 を超える）。返却値 `agentBudget.stoppedDispatchAt`（最初に保留した時点の使用数）と `held[].used`（そのノードを最後に保留と判定した時点の使用数）は別の時点の値で、後者が大きくなり得る。返却値 `agentBudget.held` は予算で保留した全ノード（他の停止理由と併存するものも含む）の観測値 `{ issue, kind, resume, used, required, chunks, needed, budgetOnly }` を issue 番号の昇順で返す（プログラムから読むなら `held`、人が読むなら note）。`agentBudget.neededLimit` は `held` のうち `budgetOnly` なものの `needed` の最小値（着手の有無に関わらず、無ければ `null`。1,000 を超え得て、そのまま `agentCallLimit` に渡せる値とは限らない）、`starved` は着手 0 件でそのようなノードがあるとき。未着手・monitoring 再開の note は、成立している停止理由をすべて優先順（halt → 新規着手抑止〔残置 worktree 上限等〕→ 前提 → 再開ゲート → 予算）に並べる。前提は、まだ決着していないもの（「前提 #A が未完了のため待機」）と、既に失敗・ブロックとして記録されたもの（「前提 #B は完了していない（失敗・ブロックとして記録済み）」）を分けて書く。予算の断片は単独でも他の理由との併記でも同じ文言（他の理由が残るノードは `starved` / `neededLimit` の対象に数えず、`held` では `budgetOnly: false`。詳細は references/agent-call-budget.md の「終了時の note の停止理由」）

## `rateLimitCoreMin` / `rateLimitGraphqlMin` / `rateLimitMaxWaitSeconds`

- 必須: 任意
- 既定: `500` / `500` / `3600`

API 残量ゲート（Issue #1022）。REST の core と GraphQL の残量を、ラン開始時・新規着手と monitoring 再開の前（dispatch の周回ごとに 1 回まで）・ラン終了時に読む（`gh api rate_limit`。core 枠は消費しない）。

- `rateLimitCoreMin` / `rateLimitGraphqlMin`: 軸ごとの残量の下限（0〜100000 の整数）。下回ると新規着手と monitoring 再開を保留する。実行中ノードの完了は優先し、実行中がある間は待たない。`0` でその軸のゲートを無効にする（残量の記録は続ける）。既定 500 の妥当性とラン開始時の取得の消費は [api-rate-limit.md](api-rate-limit.md) の「ラン開始時の取得の消費」節。
- `rateLimitMaxWaitSeconds`: 実行中が 0 のときの復帰待ちに、1 ランで使える**合計**秒数（0〜14400 の整数）。1 回の待ちは「復帰までの秒 + 5 秒・下限 30 秒」で、1 ランで 8 回まで。超えるなら待たずに新規着手を止め、返却値 `apiRate.stopped` と未着手の note に理由・残量・下限・再開可能時刻を返す。`0` は待たずに即停止。
- 範囲外・非整数・文字列は**起動時エラーで停止**する（エージェントを 1 回も呼ばない）。
- 待ちは `fixCount`・`monitorsLeft`・連続失敗・依存宣言の attempt などの再試行の回数に数えない。
- 残量の読み取り自体が失敗したときは止めずに続行し（fail-open）、連続 2 回失敗したらそのランの測定を止める。`dryRun: true` では測定しない。
- 返却値 `apiRate` の読み方と、並行ラン数の見積り方は [api-rate-limit.md](./api-rate-limit.md)。

## `orgWorkflows`

組織（Organization）の ruleset が `workflows` 規則（workflow の path を sha で固定）だけを掛けている base で、`autoMerge: true` の G0 を通すための宣言（Issue #1015）。

- 形式: `[{"path": ".github/workflows/validate.yml", "sha": "<40 桁の小文字 16 進>"}]`。最大 10 件・要素のキーは `path` と `sha` だけ。path は `.github/workflows/` 配下の `.yml` / `.yaml`（英数字と `. _ -`・`.` と `..` の成分なし・200 文字以内）。sha は必須で、ref 名だけの宣言は受けない。`repository_id` は宣言に含めない（path と sha の組で足りる）。重複は畳む。形式不正は起動時エラーで停止する。
- 既定: 未指定・`null`・`[]` は宣言なし。従来どおり Organization 継承 ruleset は `server-enforcement-missing`（detail `source`）で辞退する。
- 意味: 宣言と実測が一致するときだけ通す。実効規則と組織 ruleset の詳細の両方で、規則が workflows だけで全 workflow の path と sha が宣言に一致し、ruleset が active で `bypass_actors` が空であること。宣言した path の workflow が HEAD で出した成功の check-run は client-only に数えない（check-run 単位。同名の別 check-run や commit status は数える）。
- 限界: check-run 側で確かめられるのは path までで（event が pull_request / pull_request_target / merge_group の実行だけを認め、対象リポジトリ自身が同じ path の workflow を持つときは組織規則の実行と見分けられないため除外せず止める）、sha の固定はサーバー側の ruleset が強制していることだけを根拠とする。conclusion は `success` だけを除外の対象にする（skipped・neutral の宣言 workflow は client-only として止まる）。組織 ruleset の詳細を repo 側のエンドポイントで読めない認証（admin 権限が無い等）では `bypass`・`ruleset-fetch` で辞退する。
- 宣言は merge-gate の封筒の入力に束縛される。

## `treeFetchEpoch`

ツリー取得の検査（封筒・件数・ダイジェスト）で止まった run を `resumeFromRunId` で再開するときに、取得を呼び直すための任意の整数（0〜1000・既定 0。Issue #894）。

- 背景: 再開は prompt が同じ完了済みの agent の保存結果を開始順に再生する。検査は agent の返却の後にホストが行うため、検査に落ちた取得の返却も完了済みとして再生され、同じ args の再開は取得 agent を 1 体も起動せず同じ理由で止まる。スクリプトの中には再開ごとに変わる値が無いので、変える値は args で人が明示する。
- 効果: ルート取得の nonce の鍵素材にだけ混ぜる。前回より大きい値にして再開すると、取得の prompt が変わり、取得とそれ以降が実際に動く。それより前（`nonce:seed`・状態の読み込み等）は再生のまま使える。0 のときは従来と同一の nonce・prompt。
- 使いどころ: 取得の失敗後の再開に限る。毎回上げると取得以降の再生がすべて無効になる。
- 代替: 新しいランとして起動する（seed が変わるため全 agent が動き直し、状態の読み込みもやり直す）。
- 形式不正（負・1001 以上・小数・文字列・boolean）はエージェントを呼ぶ前に停止する。
- 注意: args を変えた再開で取得より前の保存結果が保たれることは、Workflow の公式仕様（prompt が同じ完了済み agent は再生される）から導いたもので、実機では未確認。
