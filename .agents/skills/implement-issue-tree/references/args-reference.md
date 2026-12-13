# 引数の詳細

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

SKILL.md「引数」表のうち説明が長い行の全文を置く。表には要約とここへのリンクだけを残している。本文は表から移したままで、`references/…` のパス・「後述」「前述」・「`repo` 行」「`maxResidualWorktrees` 行」などは SKILL.md（引数表）から見た表現である（「行」は本書の同名の節に当たる）。

## `maxResidualWorktrees`

- 必須: 任意
- 既定: `100`

残置 worktree 総数の上限（DoS 防止ゲートの件数軸。バイト軸 `maxResidualWorktreeBytes` と独立に併用され、判定は OR＝どちらか一方でも超過すれば新規着手を止める）。ラン開始時に横断スキャンで観測した worktree の**物理総数**（メイン worktree のみ除外。状態ファイル追跡済み＝使用中の worktree も数える。使用中かどうかはディスク消費を変えないため）がこの値を**超過**（`>`）していたら、ディスク枯渇を防ぐため**新規イシューの着手を停止**する（fail-closed。既に走行中のイシュー・monitoring の継続は停止しない）。dispatch ループは新規着手の直前に毎回「開始時観測 + 本ラン積み増し（台帳のうち削除を確認していない件数。implement / review / pr-create / fix-routing-error の新規作成台帳から、merged 確定時に消した review・security-review・pr-create を差し引く）」を再評価し、本ランの積み増しで上限を超えた時点でも以降の新規着手を停止する（バイト軸にも同種の途中経過再評価があるが、算出方法が異なるため後述）。さらに並列投入済みでまだ記録に到達していないタスク分を見込み、新規着手 1 件あたり最大で `EPHEMERAL_KIND_MAX` テーブルの合計（implement ×1 + review ×3 + pr-create ×1 + fix-routing-error ×1 = 6 件が基本。`args.securityReview` を有効にしたランは security-review ×3、base 取り込みは `maxBaseMerges` 件がさらに加わる）、monitoring 再開 1 件あたり最大 1 件（fix-routing-error 分）を予約計上し、「実測 + 予約 + 着手候補分」が上限を超える投入を止める。**monitoring 再開自体もこの予約込み判定の対象**（ただし `item.kind === 'implement'` の再開に限る。verify-close ノードとして到達した再開は `runVerifyClose` が Merge ループへ入らず fix-routing-error を積み増さないため予約 0 で対象外）であり、開始前に同じ projected 判定を適用して超過が見込まれる場合は当該イシューの再開をこの周回に限り defer する（恒久停止はしない。次周回・次回実行で予約解放後に再評価。monitoring 再開自身の開始を無条件で許可すると、monitoring 項目を順次再開し続けるだけで上限を無視して残置数を際限なく増やせるため）。予約起因の超過見込みは今周回の投入見送り（defer）に留め、予約が解放されれば再開する。実測超過は恒久停止する（ただしこの恒久停止＝`newStartSuppressed` は monitoring 再開の開始自体は妨げない設計を維持しており、上記の monitoring 再開専用 defer とは独立したゲート）。ラン開始時の横断スキャン自体が失敗した場合も、いずれかの軸が有効（`maxResidualWorktrees > 0 || maxResidualWorktreeBytes > 0`）なら残置総数を確認できないとみなして新規着手を停止する（fail-closed。両軸とも `0` 指定時のみ観測失敗でも続行。観測失敗時（`residualObserved === false`）も monitoring 再開（`item.kind === 'implement'` の再開に限る）は fail-closed で defer する — 観測できない状態での worktree 積み増しを許す fail-open を避けるため、`monitoringResumeGateDeferred` へ理由を記録してこの周回の再開を見送る（恒久停止ではない。次周回・次回実行で再評価する））。スキャン一覧が非空でも、独立取得したレコード総数との件数照合に不一致（転記の一部脱落の疑い）があれば同様に観測失敗として停止する。merged 確定時に照合つきで消せたものは差し引かれるが、保持されたもの・対象外のもの（references/recovery.md の「worktree の自動削除」節）は残るため、この上限超過時は `git worktree list` で確認し不要な worktree を `git worktree remove` で**手動削除**してから再実行する。`0` は「この件数軸のみ上限なし（チェック無効）」の明示オプトアウト（バイト軸の fail-closed には影響しない）。**負値・非整数はエラーで停止**（マージゲート入力と同じ厳格さ。誤記を黙って読み替えない）。既定値は 100（1 イシュー消化あたり 4〜6 件積み増されるため、20 では 1 ラン 3 件着手で頭打ちになる。linked worktree は object store を共有し working tree 分のみディスク消費のため 100 件でも過大ではないが、根拠は 1 リポジトリのみの実測〔≈ 3.4 MB/件〕であり、配布先ごとに追跡ファイル量が異なるため、リポジトリ非依存の絶対閾値として `maxResidualWorktreeBytes` を必ず併用する）。`maxResidualWorktreeBytes: 0` のときは本引数の既定 100 が適用されず、未指定だと起動時エラーで停止する。バイト軸と空き容量の検査は止まるので、バイト軸を外すときは本引数を明示する

## `maxResidualWorktreeBytes`

- 必須: 任意
- 既定: `53687091200`（50 GiB）

残置 worktree ディスク使用量の上限（DoS 防止ゲートのバイト軸。バイト単位。件数軸 `maxResidualWorktrees` と独立に検証・無効化でき、判定は OR）。**ラン開始時のみの観測ではない**。ラン開始時に、残置パス一覧全件へ `du -sk` を実行して KiB を単純合計する観測に加え、共有 `.git` object store を除いたメイン worktree の working tree 相当サイズ（`measureMainWorktreeContentBytes`）を新規 1 worktree あたりの安全側予約 `perWorktreeByteReserve` として確定する（素の `du` 値は object store 全量を含み過大予約になるため除外する）。件数軸の「本ラン積み増し再評価」「予約計上」と同じ形で、`perWorktreeByteReserve × (台帳件数 − 直近基準確定時点の台帳件数)` の projection（基準以降に足されて merged 確定時の削除を確認した件数は差し引く。基準以前の分が消えたときは次の実測し直しを `BYTE_REMEASURE_LEDGER_INTERVAL` の間引きに関係なく行う）をラン中の新規着手・monitoring 再開の両方の直前に毎回再評価し、超過見込みで新規着手を止める（`projectResidualBytes`。基準確定時点までの積み増しは実測基準値に既に含まれているため、そこを差し引かないと二重計上になる）。**さらに** `perWorktreeByteReserve` は開始時に確定する下限 floor 値であり、ビルド成果物等で 1 worktree が floor を超えて成長した場合 projection だけでは過小評価し得るため、使い捨て worktree 台帳が `BYTE_REMEASURE_LEDGER_INTERVAL`（3 件）積み増されるごとに残置パス一覧＋台帳パスの合計を実際に `du` し直し（`remeasureResidualBytesIfDue`）、実測が上限を超えていれば独立に新規着手を止める。**加えて、新規着手（implement）の直前には台帳増分ゲートを介さず必ず実測し直す**（`remeasureResidualBytesNow`。台帳が 3 件増えない間も実行中 worktree はビルド成果物等で成長し得るため、台帳増分だけを契機にすると容量超過後の着手を止められない fail-open が残るため。測定コストは「同一 dispatch 周回内は 1 回」の間引きで有界化する）。**この実測し直しは以後の projection の基準（`residualBytesAtStart`・台帳オフセット `byteBaselineLedgerCount`）を同一代入で更新する**（実測結果を上限超過の即時判定にのみ使って破棄すると、以後の判定が古い基準のまま容量超過の新規着手を許す fail-open になる）。合計（直近の実測基準・projection・実測し直しのいずれか）が上限を**超過**していたら新規イシューの着手を停止する（fail-closed。既に走行中のイシュー・monitoring の継続は停止しない。件数軸で既に停止済みの場合は追加の抑止はせず観測値のみログへ記録する）。測定不能（`du` が 1 件でも失敗・非0終了・許可文字集合外のパス混入）は 0 で補わず観測失敗として扱い、この軸が有効なら新規着手を停止する（`countResidualWorktrees` の「検証不可」計上と同じ fail-closed の理由。実測し直しの失敗も projection へフォールバックせず新規着手を停止する。存在しないパス〔並行 cleanup による削除〕のみ 0 として許容し、`du` 自体の実エラーのみ測定失敗とする）。**エージェントの `worktreePath` 省略・空文字で台帳に未検証エントリが生じた場合は、この時点で `git worktree list --porcelain` の物理一覧（メイン除く全件・独立レコードカウントとの件数照合付き）へフォールバックして実測を継続し、フォールバックも失敗した場合（一覧取得不成立・件数不一致・パス検証不可）のみ fail-closed で新規着手を停止する**（`buildPhysicalByteMeasureTargets`。review / pr-create / fix 系 worktree は隔離 worktree 内で detach するため branch 照合による帰属特定ができず、フォールバックは測定専用（削除経路へは流さない）で物理一覧を丸ごと差し替える）。ラン開始時観測が失敗したまま（`residualBytesObserved === false`）の場合は、monitoring 再開の projected 判定（前述の `item.kind === 'implement'` 限定の projection）自体も件数軸と同じ fail-closed 方針で defer し、観測が回復するまでそのランの monitoring 再開全体を待機させる（観測不能のまま fix-routing-error worktree の新規作成を許すと容量を確認できないまま超過し得るため）。`0` は「このバイト軸のみ上限なし（チェック無効）」の明示オプトアウト（件数軸の fail-closed には影響しない）。実ディスク空き容量の検査もこの軸が有効なときだけ働くため、`0` では空き容量の検査も行わないため、`maxResidualWorktrees` を未指定にすると起動時エラーで停止する（件数上限の明示を求める。`maxResidualWorktrees: 0` で件数軸も無効にできる）。**負値・非整数はエラーで停止**。既定 50 GiB はビルド成果物の大きいリポジトリでも誤停止しない水準として選んだ値で、配布先リポジトリのファイル量に依存しない絶対閾値として件数軸既定値 100 の妥当性を補強する。**残置サイズの合計上限とは独立に、実ディスクの空き容量そのものも新規着手・monitoring 再開の直前に毎回検証し直す**（`measureFreeDiskKib` / `remeasureFreeDiskNow`。残置合計サイズが上限（既定 50 GiB）未満でも、実ディスクの空き容量自体はそれよりずっと小さいことがあり得るため〔例: 残置 8 GiB・実空き 4 GiB の導入先では、残置サイズだけを見るゲートは 50 GiB に達するまで新規着手を止めない〕、`df -Pk` でメイン worktree が属するファイルシステムの実空き容量を測定する。**ラン開始時 1 回だけの測定では以後の消費を反映できない**ため、バイト軸の `remeasureResidualBytesNow` と同じ「新規着手・monitoring 再開の直前に必ず実測し直す（間引きは同一 dispatch 周回内 1 回）」設計を踏襲する。判定に使う必要バイト数は**単一 worktree 分の予約とだけ比較しない**（実行中タスクの未消費予約・投入済み候補自身の予約を合算していないと過小評価になる）。`projectFreeDiskReserveBytes` が「実行中タスクの残余予約（`reservedUnits`。件数軸・バイト軸 (b) と同じ「最大増分 − 記録済み数」の計算をそのまま再利用）＋着手候補自身の最大増分（`extraReserveUnits`）」の合計に **1 worktree あたりの生の容量見積り（`rawPerWorktreeByteReserve`）** を掛けて必要バイト数を算出し、実測空き容量がこれを下回れば抑止する。バイト軸の `perWorktreeByteReserve`（`clampPerWorktreeByteReserve` で容量上限に対する予算配分としてクランプ済みの値）はここでは使わない — クランプ後の値は実際の 1 worktree サイズより小さくなり得るため、実ディスクの物理的な枯渇判定に使うと危険側を見逃す。件数軸・バイト軸と同じ OR 評価＝いずれか一方でも危険側なら抑止する。測定不能時も 0 で補わず、また古い実測値をそのまま流用せず観測失敗として新規着手を停止する（fail-closed）。大容量環境や `parallel` を大きく設定する環境では、実行中タスクの投入済み予約（`reservedUnits`）の合算により必要バイト数が大きくなる（例: raw ~8 GiB × 予約合計 9 件 = 72 GiB）。ラン開始時（`reservedUnits: 0`）の停止は着手候補自身の予約のみで必要量が決まり、`args.parallel` を下げても `maxResidualWorktreeBytes` を変更してもこの必要量は減らない（`maxResidualWorktreeBytes` は残置サイズ合計の上限であり本ゲートとは独立）ため、実ディスクの空き容量を確保する（メイン worktree の gitignored なビルド成果物・依存関係の削除を含む）ことでのみ解消できる。ラン中（`reservedUnits > 0`）の停止は投入済み予約の合算が要因になり得るため、空き容量確保に加え `args.parallel` を下げることも有効）。**`rawPerWorktreeByteReserve` の更新（実測 du 由来の予約見積り再算出）が未解決 implement パス・implement 限定 du 失敗のいずれかで失敗しても、全件測定（`du` の kib）自体が成功していれば `reserveStale: true` を返すのみで `failed: true` にはしない**（`failed: true` にすると、既に容量超過を確定済みでも verify-close を止める全 kind latch へ到達しない cap latch 省略を招くため、容量超過判定・全 kind latch は全件測定成功直後に先出しで確定する）。**ただし monitoring 再開の defer 判定は別**: `reserveStale` のまま古い予約見積りで monitoring 再開を進めると再開が作る worktree の見積りが過小評価され容量枯渇を許し得るため、monitoring 再開の defer 判定は `failed || exceeded || reserveStale` の OR とし `reserveStale` も defer を発火させる（当該周回のみの一過性の待機で、次回の予約更新が成功すれば再評価される）。**`df` 実測時点から新規着手・monitoring 再開の判定直前までの間に並行タスクが worktree を記録した分（台帳増分）も、`projectFreeDiskReserveBytes` の未測定予約として加算する**（df の実測値と台帳増分は独立に古びるため、実測直後に確定した空き容量をそのまま使い回すと、その間の消費が予約にも実測空き容量にも反映されない） 測定の `count` が対象件数と一致しない結果（転記失敗）・agent 例外・出力欠落や必須フィールド欠落は一過性のエージェント失敗とみなし、別エージェントで合算最大 2 回再測定する（再測定も失敗した場合に限り fail-closed で新規着手を止める。`count` 一致で `err>0` の du 実失敗は再測定しない。Issue #566）。**測定そのもの（`du -sk` の全件合算・`df -Pk`）は `scripts/measure-residual-bytes.sh`・`scripts/measure-free-disk.sh` が行い**（Issue #603。`args.skillDir` が必要）、エージェントは `run-verified.sh` 経由のコマンドを 1 回実行して標準出力の 1 行 JSON（`nonce`・`payload`・`sha256`）を転記するだけにする。ホストは `nonce` と `sha256`、および測定した入力の SHA-256（`payload.inputSha256`。ホストが送ったパス列から再計算）を照合し、欠落・不正・不一致は上と同じ転記失敗として再測定する。この測定値は新規着手の抑止にだけ使い、マージ判定には使わない（references/script-trust-model.md）**実ディスク空き容量の必要量は予約を種別で分ける**（Issue #691）: ビルドする worktree（implement・fix-terminal・pr-create。pr-create は base とのコンフリクト解消時にビルド・テストを実行するため opt-in テストの有無によらず）は `rawPerWorktreeByteReserve`、ビルドしない worktree（review・security-review・base-merge）はラン開始時の残置実測平均（無ければメイン worktree の内容）を単価にする。monitoring 再開から起動する fix も fix-terminal 枠をビルドあり、base-merge 枠をチェックアウト単価で数える（`raw` を超えない。不明なら `raw` に戻り分割前と同じ式）。fix 実行中は旧 implement と新 fix の worktree が一時的に並ぶが、毎回の `df` 実測と高水位の引き上げで補う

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

base 側の失敗のゲート（既定は無効の opt-in）。`true` のときだけ働き、未指定・`false` では観測・新規着手の控え・状態ファイルの読み戻し・再観測を行わない。monitor が needs-fix で失敗したチェックを申告したとき、fix の前に `observe-pr.sh --mode failed-checks` の署名済み封筒で、PR の HEAD で不合格のチェック名と、その名前の base ブランチの最新コミットでの結論を取り直し、base の最新コミットでも不合格のチェックがあるときだけ fix を起動せず `blocked`（分類 `base-red`）で止め、実装の新規着手を控える。名前が同じだけでは止めない。控えを解くのは base の最新コミットでの成功の観測だけ（PR の CI の通過では解かない）で、再観測はマージ成功・CI の通過の合図（ラン開始時の観測を含めて最大 6 回）と実行中が 0 になる直前の 1 回で、1 回の再観測は base にある名前すべての結論を 1 回で取り、控えている名前を件数に依らず全部判定する。`args.aggregateChecks` に宣言した集約チェックは名前で除く（path・sha の照合は G0 の役割）。**限界**: push で CI が起動しないリポジトリや `paths` フィルタで base の最新コミットに該当チェックが走らなかった場合は証拠を得られず、ほぼ働かない（許容した限界）。boolean 以外はエラーで停止。設計は `automerge-design.md` の「base 側の失敗のゲート」。

## `observeRetryWaitSeconds`

- 必須: 任意
- 既定: `60`

監視エージェントが観測の失敗（gh の取得失敗）だけを理由に `blocked` / `quality` を返したとき（`observeFailed: true`、または手順 2 の checks 封筒の取得失敗）、監視し直す前に待つ秒数（0〜600 の整数。範囲外・整数以外は起動時にエラーで停止）。監視し直すのは 2 回までで、監視の回数は消費しない。上限に届いたら従来どおり `blocked` で終え、分類 `observe-failed` を返す。

## `repo`

- 必須: 任意（`maxBaseMerges > 0` で base 取り込みを使うなら実質必須）
- 既定: 未指定（`""`）

対象リポジトリの `owner/repo`（例: `"Fandhe-AI/agent-cli-skills"`）。`scripts/base-merge.sh` の worktree routing ガード（`--repo`。pr-create / fix の `pr-push.sh`（`--mode prepare` / `push` / `pr` の 3 モード）と、観測スクリプト `observe-pr.sh`（gh 呼び出しを `-R` 付きにする）にも同じ値を渡す。origin の fetch URL と push 先 URL の全行が、host github.com で owner/repo がこの値と大文字小文字を区別せず完全一致、かつ `gh pr view` の number と headRefName が一致すること）が期待する owner/repo（`expectedRepo`）として使う、人間が明示するホスト側入力。**エージェントの自己申告値（外部チェック観測エージェント等）は一切使わない**（自己申告値を信頼境界に使うと誤配置 worktree からの別リポジトリへの push を防げない）。未指定は `expectedRepo` を空文字のまま確定し、base 取り込み（`baseMergePrompt` の起動）を行わず conflicting は即 `blocked` / `blockedReason: "quality"` で終端する（fail-closed。実装・push 前 Review・PR 作成・CI 監視は値によらず自動で進む）。**形式不正（`isValidRepoSlug` の owner/repo 形式を通らない値）は起動時にエラーで停止**（マージゲート入力と同じ厳格さ。誤記を黙って未指定へ読み替えるとガードが静かに弱まるため）

メイン作業ディレクトリ（隔離なし）で動く gh（plan・close・recover・prereq:probe・pr-bind / merged-probe / merge-verify・merge-exec・merge・low-comment・notify-blocked）は、`args.repo`（無ければツリー取得の封筒の repo）へ `--repo` / `-R` / `repos/<repo>/…` で束縛する。カレントの `{owner}/{repo}` の解決には頼らない（Issue #1236）。例外は 2 つ: `gh pr merge` の形（ガードが完全一致で照合し、`--match-head-commit` が sha に束縛する）と、worktree の routing ガードの `gh issue view`（worktree が想定のリポジトリかをカレントの解決で確かめるのが役目）。

隔離 worktree はカレントの checkout から切られるため、`args.repo` がカレントと違う通常ランは成立しない。そこで `args.repo` を指定したランは、着手の前に `detect:cwd-repo`（`repo-scan.sh --mode cwd-repo`）でカレントのリポジトリ（`gh repo view`）と照合し、`dryRun` 以外で一致しなければ `cwd-repo-mismatch`、判定できなければ `cwd-repo-unverified` で停止する（返却は report-format.md）。対処は `args.repo` の checkout から起動し直すこと。照合は `gh repo view` の解決先（`GH_REPO`・`gh repo set-default` を含む）と checkout の `origin` の fetch・push の全 URL の両方が `args.repo` と一致したときだけ一致と読む（範囲と保証しないこと: script-trust-model.md の `repo-scan.sh` の行）。`dryRun` は束縛済みの読み取りだけなので止めず、返却の `cwdRepoCheck` に結果を載せる。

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

## `aggregateChecks`

全 PR で起動する 1 本の workflow が、変更パスの判定 → `workflow_call` のテスト（`if` で絞る）→ 集約ジョブ（`if: always()`。例: `ci-complete`）で締まる構成で、`autoMerge: true` の G0 (f)（client-only の不在）を通すための宣言（Issue #1120）。必須チェックを集約ジョブだけにすると、配下のジョブの check-run は required に載らないため、宣言なしでは `server-enforcement-missing`（detail `client-only`）で止まる。`orgWorkflows` と同じく、人が確かめた版を宣言し、G0 が実測と一致したときだけ通す。

- 形式: `[{"name": "<集約チェック名>", "path": ".github/workflows/ci.yml", "sha": "<40 桁の小文字 16 進>", "pinPaths": ["scripts/ci-gate.sh"]}]`（`pinPaths` は任意）。最大 10 件・キーは `name`・`path`・`sha` と任意の `pinPaths` だけ。`pinPaths` は `coveredChecks` と同じ形（repo 相対のパス 1〜10 件・重複なし・英数字と `.` `_` `-` の成分を `/` で区切る・255 文字以内・`.` と `..` の成分なし）で、集約ジョブが依存する `.github/workflows` の外のファイル（スクリプト・composite action など）を宣言する。`name` は required context と同じ受理条件（1〜255 文字・制御文字と前後空白は不可）、`path` と `sha` は `orgWorkflows` と同じ形式（path は `.github/workflows/` 配下の `.yml` / `.yaml`。sha はその workflow ファイルの **git blob sha**。commit sha ではない）。完全に同じ要素の重複は畳み、同じ `name` に別の `path`・`sha`・`pinPaths` を重ねると起動時エラー（比較は JSON 文字列なので、同じパスでも順序が違えば別扱い）。宣言した `path`（`.github/workflows` 配下）は tree oid と blob sha の照合で既に固定されるので `pinPaths` に書かない（書いても照合は変わらない）。`.github/actions` の composite action や `.github/scripts` のスクリプトは `.github/workflows` の外なので、集約側では `pinPaths` に書かない限り照合されない（`coveredChecks` が `.github` 全体を見るのとは異なる）。文字列だけの旧形式は受けない。形式不正は起動時エラーで停止する。
- 既定: 未指定・`null`・`[]` は宣言なし。今までどおり client-only の check-run は 1 件でも辞退する。
- 運用者が宣言の前に確かめること（G0 は workflow を解析しないので、ここが除外の根拠になる）:
  1. 宣言する workflow ファイルを読み、集約ジョブが `needs` に**全ジョブ**（変更パスの判定・`workflow_call` を呼ぶジョブを含む）を列挙し、`if: always()` で `needs.*.result` を判定して失敗・cancelled を失敗にしていること。
  2. その版の blob sha を取る。例: `git rev-parse origin/main:.github/workflows/ci.yml`（`git hash-object .github/workflows/ci.yml` でも同じ値）。
  3. その sha を宣言する。workflow を変更するたびに、変更後の版を読み直して sha を更新する（PR が `.github/workflows` 配下を 1 つでも変えていると除外は効かなくなる。`pinPaths` ありの宣言でも同じ）。
  4. 集約ジョブとその `needs` のジョブが実行するスクリプト・設定・composite action の参照先を洗い出し、`.github/workflows` の外にあるものは全部 `pinPaths` に入れる（10 件に収まらなければディレクトリで宣言するか、依存を寄せる）。依存の網羅性は G0 が検証できない（workflow を読まない）ので、宣言漏れは宣言した repo の責任になる（残るリスク R6）。
  - 集約ジョブが `uses: ./.github/workflows/x.yml` で呼ぶ reusable workflow の中にある場合（例: `ai-review / ai-review-gate`）、宣言する `path` は run の path（呼び出し元ファイル）で、sha が固定するのも呼び出し元ファイルだけになる。`needs` と `if: always()` の判定は呼び出し先ファイルにある。PR による呼び出し先の変更は、除外の条件の tree oid の一致（下記）で除外しない。base 上で呼び出し先が変わった場合は、宣言した sha は呼び出し元だけを固定するため、人が確かめた版と異なり得る（現行動作）。`uses:` が別リポジトリの workflow を指す場合は、その中身はこの宣言では固定されない。いずれの場合も、呼び出し先も読んで確かめ、変更のレビューを別途行う。
- 除外の条件: 宣言ごとに、次の全部を満たしたときだけ、その集約と同じ check suite の GitHub Actions の check-run を client-only から除く（check-run 単位）。どれか 1 つでも確かめられなければ除かず、client-only として止まる（fail-closed）。
  - HEAD に同名の check-run があり、App を問わず全件が GitHub Actions（app.id 15368・slug `github-actions`）発行の completed / success。同じ suite・同じ App の中に再実行の古い attempt があれば id 最大の 1 件だけを見る（再実行で通す）。suite をまたぐ同名は全件が success のときだけ成立する。skipped・neutral・failure・未完了・cancelled の残存は成立させない。
  - required status checks に同じ名前が `integration_id` 15368 で載っている（未束縛・別 App の登録では成立しない）。
  - HEAD と base ブランチ先端の `.github/workflows` ディレクトリの tree oid が一致し、40 桁の 16 進で取れている（PR が `.github/workflows` 配下を 1 つも変えていない。宣言していない workflow や reusable workflow の呼び出し先だけを変える PR も除外しない）。oid が無い・null・40 桁 16 進でない・両側で一致しない場合は除かず client-only として止まる（oid の型が文字列でないなど応答の形が崩れているときは `client-only-fetch`（err 1）で止まる）。base が先に進んで `.github/workflows` が変わっていても一致しなくなるので、その場合は base を取り込んでから再実行する。
  - 宣言が `pinPaths` を持つときは、上の `.github/workflows` の tree oid の一致に**加えて**（置き換えない。`pinPaths` は締める方向だけに働く）、その全パスの oid（tree か blob）が HEAD と base ブランチ先端で一致し 40 桁 16 進で取れている。取れない（null・パスが無い場合を含む）・一致しないなら、その宣言では除かず client-only として止まる（別の宣言には影響しない）。別名の欠落・errors・形の崩れは `client-only-fetch`（err 1）。`.github/workflows` 全体の tree oid の一致を `pinPaths` ありの宣言でも外さないのは、外すと集約 workflow が呼ぶローカルの reusable workflow（`pinPaths` に無いもの）を常に success に書き換えた PR が除外を通るため（Issue #1175 の決定）。パスは `AggWorkflowTrees` に集約専用の別名（`q<i>h`・`q<i>b`。`coveredChecks` の別名 `p<i>h`・`p<i>b` とは共有しない）として足して同じ 1 回の問い合わせで取る（呼び出し回数は増えない）。`pinPaths` の無い宣言の照合は変わらない。
  - HEAD と base ブランチ先端の `.github/workflows` 直下で、宣言した path のファイルが blob で、blob sha が宣言の sha と一致する。tree oid が一致すれば両側の blob sha は同じ値になるが、宣言の sha との照合として両側を見る。
  - 宣言の suite すべてについて、その suite の workflow run（`actions/runs?check_suite_id=`）が 1 件で、path が宣言の path・event が `pull_request` / `pull_request_target` / `merge_group`・head_sha が HEAD。`push` など通常の event の run は認めない（push と pull_request で二重起動する構成は、push の suite があると成立しない）。run の status・conclusion は問わない。
  - 成立した suite が 1〜10 件（0 件・11 件以上なら何も照会せず、除かず client-only として止まる）。
- 除かれる範囲: 検証できた宣言の suite に属する GitHub Actions の check-run。兄弟の status・conclusion は問わない（`if` で skipped になったジョブを通すため）。別 suite・別 App・suite id が取れない check-run と commit status は除かず client-only に数える。兄弟の失敗・pending は G0 を通っても、続く checks 段（`gh pr checks`）が `checks-not-green` で止める。
- 運用上の影響: PR が `.github/workflows` 配下を変えると、その PR では集約による除外を使えず、自動マージは `server-enforcement-missing`（detail `client-only`）で止まる（workflow の変更は人がレビューしてマージする）。PR が宣言の `pinPaths` のどれかを変えた場合も、その宣言の除外は使えず client-only で止まる。
- API 呼び出し: 宣言のうち check-run の条件を満たしたものがあるときだけ、tree oid と blob sha を読む GraphQL（`AggWorkflowTrees`。問い合わせは 1 回で追加の呼び出しは増えない。`pinPaths` は全宣言の和集合を昇順・重複除去して別名 `q<i>h`・`q<i>b` として同じ問い合わせに入るので回数は増えず、`coveredChecks` と併用しても 1 回）を 1 回、続けて tree oid と blob sha が合った宣言の suite ごとに workflow run の REST を 1 回（最大 10 回）呼ぶ。宣言なしの経路は従来と同じで追加の呼び出しは無い（`pinPaths` も `coveredChecks` も無ければ問い合わせ文字列は従来とバイト一致）。取得失敗・形の崩れ・errors・check-run の id や suite id が数値でないときは `client-only-fetch`（err 1）で止める。
- 宣言は merge-gate の封筒の入力に束縛される（`--org-workflows` の欄の次に固定の位置で足す。集約だけのときは `--org-workflows` の欄が空になる）。束縛される宣言の文字列は `pinPaths` を含み、`pinPaths` だけ違う宣言で検証した封筒も受理しない。`pinPaths` を宣言しなければ封筒の入力は従来とバイト一致。別の宣言で検証した封筒は受理しない。
- 残るリスク（G0 が検出できないもの。サーバーが強制しない部分は人のレビューと ai-review で扱う）:
  - R1: 集約ジョブの `needs` に漏れがあっても検出できない。根拠は「宣言した sha の workflow を人が確かめた」ことだけで、確かめた版を誤れば漏れたジョブの失敗はサーバー側のマージ条件にならない（クライアント側は checks 段が止めるが、同じ認証での直接マージはサーバーが止めない）。集約ジョブが呼び出し先の reusable workflow にある場合、sha は呼び出し元ファイルだけを固定する。PR による呼び出し先の変更は tree oid の一致で除外しないが、base 上で呼び出し先が変わった場合は宣言した sha が人の確かめた版と異なり得る（現行動作）。`uses:` が別リポジトリの workflow を指す場合は固定されない。`GITHUB_TOKEN` で API から作った check-run が同じ suite に入る場合も同類として扱う。
  - R2: PR が集約の定義（`needs`・判定の処理）や `.github/workflows` 配下のどのファイルを書き換える経路も、tree oid と HEAD の blob sha が合わなくなるため除外が効かない。PR が同名ジョブを持つ別の workflow を足しても、その suite の workflow run の path が宣言と合わず、同名の suite のどれかが検証できなければ宣言ごと除かない。同じ workflow に `name:` が同じジョブを複数置くと、同じ suite・同じ App の同名は id 最大の 1 件だけを見るため、id の小さい failure が隠れ得る（再実行の古い attempt と区別できない）。この場合は宣言した sha が変わるので、人が読み直す段階で見つける。`pinPaths` のパスを書き換える経路も oid の不一致で除外が効かない。
  - R3: 集約ジョブに `if: always()` が無いと、上流の失敗で skip された集約がサーバー側では合格扱いになる。G0 は `success` だけを認めるのでクライアント側では止まるが、直接マージはサーバーが止めない。`if: always()` の有無は宣言の前に人が確かめる。
  - R4（運用）: suite をまたぐ残存 check（concurrency で cancel された古い run の集約）があると集約は不成立になり、古い suite の兄弟も client-only に数える。checks 段が通っても G0 だけが止まるが、サーバー側も残存 check で BLOCKED になるため判定は食い違わない。復旧は [residual-check.md](./residual-check.md) の手順に従う。
  - R5（時点の限界）: blob sha は G0 の時点の HEAD と base の値で、run が実行された時点の workflow の版ではない。run からは使った版を読めないため、run の後に base 側の workflow が宣言の版へ変わった場合などは区別できない。
  - R6: `.github/workflows` の外にあって `pinPaths` に書いていない依存（`.github/actions` の composite action・`.github/scripts` や repo 内のスクリプト・別リポジトリの action や reusable workflow・実行時に取得するもの）を PR が変え、集約を常に success にする経路は検出できない。この経路は ai-review と人のレビューで扱う（宣言する repo の義務は上の手順 4）。

## `coveredChecks`

required の集約 gate（例: `ai-review / ai-review-gate`）だけを必須チェックにし、gate の `needs` に入るジョブ（codex・antigravity）と、`needs` には入れず gate のステップが結果を読んで判定に含めるジョブ（local LLM のレビューなど。check-run 自体は赤・pending もありうる）を同じ reusable workflow の呼び出しで並べる構成で、`autoMerge: true` の G0 (f)（client-only の不在）と checks 段を通すための宣言（Issue #1126）。宣言なしでは、required に載らない兄弟の check-run が client-only として `server-enforcement-missing`（detail `client-only`）で止まり、gate が代表するジョブ（`needs` の外の local LLM など）の失敗・pending は checks 段で止まる。`aggregateChecks` と違い宣言した版（blob sha）を固定しないので、gate がどのジョブを代表するかは人の判断だけが根拠になる。ただし PR が gate の判定の依存ファイル（`.github` 配下全体と、宣言した `pinPaths`）を変えていない（HEAD と base の oid が一致する）ときだけ除く。**gate の判定が依存するファイルは `.github` 配下に置くか `pinPaths` で宣言する（下の「宣言する repo の義務」）。宣言の外の依存は照合できない。**

- 形式: `[{"gate": {"app": "<App slug>", "context": "<gate の required context>"}, "covers": ["<context>", "<名前空間> / <名前> / *"], "pinPaths": ["<任意。repo 相対のパス>"]}]`。最大 5 件・キーは `gate`・`covers`・`pinPaths`（任意）と `gate` の `app`・`context` だけ。
  - `gate.app` は GitHub App の slug（英小文字・数字・`-`、39 文字以内）。`gate.context` は required context と同じ受理条件（1〜255 文字・制御文字と前後空白は不可）で、` / ` を含む。最後の ` / ` より前を名前空間 N とする（`ai-review / ai-review-gate` なら `ai-review`）。
  - `covers` は 1〜20 件・重複なし。各要素は完全一致か、末尾が ` / *` の前方一致（`*` はそこだけ）。どちらも `N / ` で始まり、その後に 1 文字以上ある（`ai-review / *` のような名前空間そのものの前方一致・`*` 単独・別の名前空間は受けない）。前方一致 `P / *` は `P / ` で始まる名前に一致する。
  - `pinPaths` は任意で、gate の判定が `.github` の外のファイル（例 `scripts/review-gate.sh`・`tools/`）に依存するときに宣言する。1〜10 件・重複なし。各要素は repo 相対のディレクトリかファイルのパス（英数字と `.` `_` `-` の成分を `/` で区切る・255 文字以内）で、絶対パス・空・`.` と `..` の成分・末尾や連続の `/`・glob（`*` `?` `[`）・空白は受けない。宣言したときだけ正規化後の要素に置く（宣言なしの封筒の入力は従来とバイト一致）。例: `ai-review-multi.yml` の gate は `.github/workflows` 内のシェルと別リポジトリの reusable workflow だけで判定するので `pinPaths` は要らない。
  - covers が gate 自身・別の gate に一致する宣言、同じ gate の重複、`aggregateChecks` の `name` と同じ gate は受けない。
  - 形式不正は起動時エラーで停止する。未指定・`null`・`[]` は宣言なしで、従来と同じ動作（gh の呼び出し列・封筒の入力もバイト一致）。
- 宣言する repo の義務（Issue #1138）: `coveredChecks` を宣言する repo は、gate の判定が依存するファイルを **`.github` 配下に置くか、`pinPaths` に全部宣言する**。G0 は依存の網羅性を検証できない（gate の中身を読まないため）ので、宣言の漏れは機械では止まらず、宣言した repo の責任になる。宣言の前に次を確かめる。
  - gate のジョブが実行するスクリプト・設定・composite action の参照先を洗い出し、`.github` の外にあるものは `pinPaths` に入れる（`scripts/review-gate.sh` なら `"pinPaths": ["scripts/review-gate.sh"]`）。10 件に収まらないときは、依存を `.github/scripts` などの配下へ寄せてから宣言する。
  - gate が別リポジトリの reusable workflow・action を可変参照（`@latest`・ブランチ名）で呼ぶ依存は宣言できない（R6）。呼び出し先の変更は呼び出し先のリポジトリのレビューで扱い、宣言する repo は残るリスクとして受け入れる。
  - 宣言の漏れがあっても、`coveredChecks` が弱めるのはクライアント側の除外だけで、サーバーの強制は変わらない（R2 の末尾）。
- gate が成立する条件（G0。どれか 1 つでも満たさなければ除かず、client-only として止まる）:
  - `apps/<gate.app>` で App ID G を引ける（slug ごとに 1 回。取れなければ `client-only-fetch`（err 1））。
  - required status checks に `{context: gate.context, integration_id: G}` がある（未束縛・別 App の登録では成立しない）。
  - HEAD に gate と同名の check-run があり、(check_suite.id, app.id) ごとに id 最大の 1 件（最新 attempt）に畳んだ全件が App G 発行の completed / success（別 App の同名・別 suite の cancelled の残存・skipped・neutral は成立させない）。
  - 成立した suite が 1〜10 件。check-run の id・suite id が数値でなければ `client-only-fetch`（err 1）。
  - HEAD と base 先端の `.github` ディレクトリの tree oid が一致し（PR が workflow・`.github/actions` の composite action・`.github/scripts` などを 1 つも変えていない）、全宣言の `pinPaths` の各パスの oid（tree か blob）も HEAD と base で一致する。`aggregateChecks` と同じ GraphQL（`AggWorkflowTrees`）に別名（`.github` は `gh`・`gb`、パスは重複を除いた昇順に `p<i>h`・`p<i>b`）を足して取り、両方の宣言があっても 1 回だけ呼ぶ（集約の照合は `.github/workflows` の tree oid を見て、`pinPaths` ありの集約宣言はそれに加えて別名 `q<i>` で各パスを見る。`pinPaths` の無い集約だけの宣言の照会は変えない。併用すると、`.github`（workflows 以外を含む）を変える PR は gate 側で止まる）。上の条件で gate が 1 件以上成立したときだけ照会する。どれか取れない（パスが無い場合を含む）・一致しないなら gate を 1 件も成立させず、何も除かない（client-only として止まる）。応答の errors・別名の欠落・形の崩れは `client-only-fetch`（err 1）。
- 除かれる範囲: name が covers に一致し、App G 発行で、gate が成立した suite に属し、required の context でない check-run。status・conclusion は問わない。別の名前空間・covers に無い名前・別 suite・別 App の check-run と commit status は除かず client-only に数える。required の context は covers に一致しても除かない（checks 段がそのまま判定する）。
- checks 段: 除いた名前があるときだけ `gh pr checks` を `--json name,state` で取り、G0 で実際に除いた名前の行を判定から外す（covers を当て直さない）。行は名前でしか区別できないので、次の両方を満たす名前に限る。
  - G0 の時点: 除外前の全 check-run（集約・組織の宣言で除く前）と commit status に、除いていない同名が残らない（集約の suite の同名の失敗を隠さない）。
  - `gh pr checks` の後: check-run と commit status をスナップショット（`PrObserveSnapshot`）で取り直し、その名前の check-run が 1 件以上あって全部 G0 で除いた check-run（id で照合）で、同名の commit status も無い。check-run と commit status は消えないので、後から取った集合は `gh pr checks` が見た行を含む。G0 の後に別 suite・別 App・再実行で増えた同名の行は外さず判定させる。取り直しの失敗は `checks-fetch`（err 1）、head が変わっていれば `head-moved`（detail `head-changed`）。
  - 終了コード 8（pending あり）は、残りが全件合格のときだけ通す。除いた名前が無ければ従来の取得（`--json state`）と同じ。
- monitor（助言的）: 宣言があるとき、手順 3 の CI 完了待ち（`observe-pr.sh --mode checks --until settled`）と base 側の失敗のゲート（`--mode failed-checks`）に `--covered` で同じ宣言を渡す。gate の同名の最新 attempt が全件 gate.app の slug の App の success のときだけ、covers に一致する同じ App・同じ suite の check-run を数えない（required の照合と App ID の照会はしない = REST の呼び出しは増えない）。gate が未完了・失敗なら除かず数える。除外はスナップショット全件に当ててから同名の重複を畳む（先に畳むと、除く run が同名の別 suite の古い失敗を隠す）。依存ファイルの oid は照合しない（照会を増やさない）。PR が依存ファイルを変えた場合も monitor は除く。`autoMerge: true` のランでは、マージ可否は G0（`.github` と `pinPaths` の oid の照合を含む）と checks 段が自分で取り直して決め、monitor の結果をマージ経路の入力に使わない。既定（`autoMerge: false`）のランは merge-gate を通らないので、PR が依存ファイルを変えて gate を常に success にした場合も、monitor は兄弟を数えずにマージ可能状態（ready）で止まり得る（残るリスク。人がマージする前に依存ファイルの差分を確かめる。サーバー側は required の gate だけを見る）。
- API 呼び出し: G0 で slug ごとに `apps/<slug>` を 1 回（gate 1 件なら 1 回）と、gate が成立したときに `AggWorkflowTrees` を 1 回（`aggregateChecks` で呼んだ後なら 0 回。`.github` と `pinPaths` の別名は同じ問い合わせに入るので、件数を問わず回数は増えない）。checks 段で外す名前があるときに `PrObserveSnapshot`（check-run のみ）をページ数分。宣言なしの経路は従来と同じで追加の呼び出しは無い。
- 宣言は merge-gate の封筒の入力に束縛される（`--org-workflows`・`--aggregate-checks` の欄の次の固定の位置。前の欄は空でも置く）。observe-pr の封筒も、宣言を渡したときだけ入力の最後の行に足す。別の宣言で検証した封筒は受理しない。
- 残るリスク（G0 が検出できないもの）:
  - R1: gate が covers の一部しか `needs` に持たない（local LLM のように gate のステップが別の経路で読む設計を含む）・`if: always()` で失敗を失敗にしていなくても検出できない。根拠は「gate が covers を代表する」という人の判断だけ。
  - R2: PR が `.github` 配下（workflow・composite action・スクリプト）か `pinPaths` のパスを書き換える経路は、oid が base と合わなくなるため除外が効かない（client-only として止まる）。照合するのはこの 2 つだけで、宣言の外の依存（`.github` の外にあって `pinPaths` に書いていないファイル・別リポジトリの reusable workflow や action〔R6〕・実行時に取得するもの）は照合できない。PR がそれらを変えて gate を常に success にしても検出できない。依存を `.github` 配下に置くか `pinPaths` で宣言するのは宣言する repo の義務（上の「宣言する repo の義務」）で、それ以外の依存は人のレビューと ai-review で扱う。サーバー（ruleset）が強制するのは required の gate だけなので、同じ改変は `coveredChecks` が無くても gate を通して手動でマージできる。クライアント側でゲートする条件はサーバー側で強制される条件の範囲に収まり（G0 の不変条件）、この残るリスクで `coveredChecks` がサーバーより弱くなることはない。
  - R3: covers に一致する名前のジョブを同じ workflow（同じ App・同じ suite）に足す変更は、PR の中では R2 の oid の照合で除外が効かない。base に入った後は宣言の対象になり、その失敗はマージ条件にならない（base の workflow の変更は人のレビューで扱う）。
  - R4（運用）: suite をまたぐ gate の残存（concurrency で cancel された古い run の gate）があると gate は不成立になり、兄弟は client-only に数える。復旧は [residual-check.md](./residual-check.md) の手順に従う。
  - R5（時点の限界）: oid は G0 の時点の HEAD と base の値で、run が実行された時点の版ではない。checks 段で外す行は、`gh pr checks` の後に取り直した check-run の id で G0 の除外と対応づける。
  - R6: gate が別リポジトリの reusable workflow（`@latest` などの動く参照）の中にある場合、gate がどのジョブを `needs` に持つかは呼び出し先の版で変わり、宣言はその版を固定しない。呼び出し先の変更は呼び出し先のリポジトリのレビューで扱う。可変参照の呼び出し先は `pinPaths` でも宣言できないので、この依存は宣言する repo が受け入れるリスクとして残る。
  - R7（運用）: covers に一致する名前のジョブを別の workflow ファイル（別 suite）で出すと除けず、client-only として止まる（安全側）。gate と同じ呼び出しの中に置く。
  - gate が代表するジョブの check-run 自体の失敗・pending はサーバー側のマージ条件にならず、クライアント側でも止めない（この宣言の目的）。その結果の扱いは gate が持つ（local LLM は完走して P0/P1 のときだけ gate が落ちる）。

## `treeFetchEpoch`

ツリー取得の検査（封筒・件数・ダイジェスト）で止まった run を `resumeFromRunId` で再開するときに、取得を呼び直すための任意の整数（0〜1000・既定 0。Issue #894）。

- 背景: 再開は prompt が同じ完了済みの agent の保存結果を開始順に再生する。検査は agent の返却の後にホストが行うため、検査に落ちた取得の返却も完了済みとして再生され、同じ args の再開は取得 agent を 1 体も起動せず同じ理由で止まる。スクリプトの中には再開ごとに変わる値が無いので、変える値は args で人が明示する。
- 効果: ルート取得の nonce の鍵素材にだけ混ぜる。前回より大きい値にして再開すると、取得の prompt が変わり、取得とそれ以降が実際に動く。それより前（`nonce:seed`・状態の読み込み等）は再生のまま使える。0 のときは従来と同一の nonce・prompt。
- 使いどころ: 取得の失敗後の再開に限る。毎回上げると取得以降の再生がすべて無効になる。
- 代替: 新しいランとして起動する（seed が変わるため全 agent が動き直し、状態の読み込みもやり直す）。
- 形式不正（負・1001 以上・小数・文字列・boolean）はエージェントを呼ぶ前に停止する。
- 注意: args を変えた再開で取得より前の保存結果が保たれることは、Workflow の公式仕様（prompt が同じ完了済み agent は再生される）から導いたもので、実機では未確認。
