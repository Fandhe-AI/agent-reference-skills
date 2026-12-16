# 救済ラウンドの終端分類と PR を取り残さないための停止と分類

本書は [automerge-design.md](../automerge-design.md)（索引）から分けた主題別ファイル。救済ラウンドの終端分類・base 側の失敗のゲート（`args.baseRedGate`）・対象外スレッドだけが残った PR・観測の失敗の再試行・止まった PR の分類を置く。他のファイルの節を指すときはファイル名と節名で書く。

### 救済ラウンドの終端分類

merge 監視ループ（`runMergeLoop`）は「強制スレッド再走査の救済ラウンド」機構を持つ（SKILL.md の「強制スレッド再走査の救済ラウンド」節参照）。本節はその終端分類の判定表と設計根拠を記録する。実装は `reconcileRescueRoundState(lastState, rescueRoundActive, timeoutExecReason)`（`scripts/implement-issue-tree.js`）、回帰テストは `dev/implement-issue-tree/tests/merge-loop-rescan.test.mjs`。

**設計上の制約**:

1. 救済ラウンドが monitor 由来の `timeout` で終端しても、`terminalStatus` を `blocked`（halt 非カウント）から `failed`（halt カウント）へ化けさせない（救済機構のない経路と同じく `blocked` に保つ）。
2. `lastState` は書き換えず、「終端 status だけを品質ブロック（`blocked`）へ分類する」指示を返す（`lastState` を `'unresolved-comments'` へ書き換えると fix ループを誤って起動させる）。
3. 判定地点はラウンド末尾（monitor 結果の直後）ではなく、救済ラウンドであることを「予約 → 今ラウンドの `active` フラグへ移送」した上で、ループ退出後の単一 choke point（`break` / `continue` / `while` 条件 `false` のすべてが通る）に置く（ラウンド末尾で判定すると、同一ラウンドで merge-exec が返す一過性 reason（`head-moved` / `checks-not-green` / `merge-failed`）を `classifyMergeExecDispatch` が `lastState` を `timeout` へ写像するケースを見逃す）。
4. choke point での判定内容は timeout の出所別に分類する（出所を問わず一律 `blocked` にすると、恒常的な merge-exec 失敗（特に `merge-failed`）が halt 連続カウントに一切算入されず、同じ救済経路へ再入し続けて halt 防御を迂回できる）。

**timeout の出所と判定表**:

| 出所 | 発生経路 | `timeoutExecReason` | 終端分類 |
|------|---------|---------------------|---------|
| monitor 由来 | 監視エージェント自身が `timeout` を返す（merge-exec は起動しない） | `''`（空） | `blocked`（halt 非カウント。次回ラン monitoring 再開対象） |
| merge-exec 由来 | monitor が `ready` → merge-exec が `head-moved` / `checks-not-green` / `merge-failed` → `classifyMergeExecDispatch` が `timeout` へ写像 | `'head-moved'` / `'checks-not-green'` / `'merge-failed'`（分岐条件のリテラル） | 既定の `failed`（halt カウント対象） |
| （救済ラウンド外） | `rescueRoundActive === false` | 問わない | 分類を変えない（既定の `failed` のまま。実失敗を隠さない） |

`timeoutExecReason` が想定外の非空値を持つ場合も merge-exec 由来（`failed`）側へ倒す（fail-closed。halt 防御を弱める方向のフォールバックを作らない）。

**設計根拠**:

- **monitor 由来を `blocked` に留める理由**: 救済は「未解決スレッドの内容を取り直すための追加試行」であり、観測に失敗しても「未解決スレッドが残っている」という元の品質ブロックの事実は変わらない。
- **merge-exec 由来を `failed` へ戻す理由**: 救済ラウンドの再走査自体は成立しており（`forceThreadRescan` は monitor が `unresolved-comments` / `ready` を返した時点で解除済み）、未解決スレッドが残っているとは断定できない。実体はマージ操作そのものの失敗である。
- **3 reason を一律 `failed` にする理由（パリティであり新しい厳格化ではない）**: 救済ラウンド**外**の同じ reason は現状すでに、監視予算が尽きた時点で `failed` 終端になる。救済ラウンド内だけ `blocked` へ倒すと、恒常的な merge 失敗ほど halt 防御から逃れやすくなるという逆転が生じる。一律 `failed` は非救済ラウンドとの対称性（パリティ）であり、`dev/implement-issue-tree/tests/merge-loop-rescan.test.mjs` の「対称ケース」テストが両者の結果一致を検証する。
- **運用上の帰結（明記する）**: monitor の楽観的 `ready` と merge-exec の `checks-not-green` が食い違うケースは、救済ラウンドで起きた場合も次回ラン自動再開（`blocked`）ではなく `failed` 終端になる。追跡は失われない — `lastExecDeferralNote`（一過性 reason の直近の見送り理由）が終端 note へ運ばれる。

**配線（`timeoutExecReason` の受け渡し）**:

`roundTimeoutExecReason`（ループ外で宣言・ラウンド先頭で `''` へリセット）が出所を運ぶ。宣言をループ外に置く理由は `forceThreadRescanBudgetUsed`（延長ラッチ・ラウンドを跨いで**保持する**契約）と同じ「ループ内宣言だと毎ラウンド初期化される」ためではなく、choke point・一過性 reason 分岐・ラウンド先頭リセットの 3 箇所すべてから同一変数を参照・代入する必要があるという JS のスコープ上の都合にすぎない。むしろ意味は逆で、この変数は**ラウンドを跨いで保持してはならない**（リセットを落とすと前ラウンドの merge-exec 由来 reason が今ラウンドの monitor 由来 timeout へ漏れ、`blocked` が静かに `failed` へ化ける）。一過性 reason 分岐（`head-moved` / `checks-not-green` / `merge-failed`）は分岐条件の**リテラル** `execReason` のみを代入し、エージェント自己申告の自由テキスト（`execSummaryText`）は代入しない（A03 インジェクション対策。分類入力に未検証文字列を混入させない）。`dev/implement-issue-tree/tests/merge-loop-rescan.test.mjs` の構造アサーションがリセット位置・代入内容の両方を固定する。

## PR を取り残さないための停止と分類

fix では直せない理由で止まる PR が、fix の回数を空費したり、止まった理由が分からないまま open で残ったりしないようにする。どのゲートも **止める向き（fix を呼ばない・新規着手を控える）にだけ働き**、マージ判定（merge-exec の自己取得）には何も渡さない。止めた PR は `blocked`（halt 非カウント・次のランで monitoring から再開）で終端し、分類を状態ファイルの項目の `strandedKind` と返却値 `strandedPrs` に載せる。

### base 側の失敗のゲート（`args.baseRedGate`）

- **既定と限界**: 既定は false（opt-in）。`true` を指定したランだけで働き、未指定・`false` では観測・新規着手の控え・状態ファイルの `baseRedChecks` の読み戻し・再観測のどれも行わない。止める根拠は「PR の HEAD で落ちたチェックが、base ブランチの最新コミットでも落ちている」という観測（証拠）で、PR 間の名前の一致ではない（無関係な PR が同名のチェックをそれぞれの変更で落としても止めない）。**push で CI が起動しないリポジトリ（base の最新コミットにチェックが 1 件も無い。`ruleset-policy.md` の「補償策が成立しないリポジトリ」と同じ状況）や、`paths` フィルタで base の最新コミットにそのチェックが走らなかった場合は証拠を得られず、ゲートはほぼ働かない（オーナー判断で許容した限界。止めない向きに倒れ、従来どおり fix へ進む）。** 以下は `true` のときの挙動
- **背景**: 依存に新しい advisory が出るなど、base 側の理由で全 PR の同じチェックが落ちることがある。fix は依存の更新などをできない（承認が要る）ので、PR ごとに fix が回数の上限まで空回りし、新規着手も止まらなかった。
- **起動の合図**: monitor が needs-fix で `failedChecks`（失敗したチェックの名前）を申告した、または `baseFailureSuspected: true` を返したときだけ観測する。申告が無いラウンド（旧エージェント出力を含む）は従来どおり。`failedChecks` は件数・長さの上限を schema に置かない（大きな CI マトリクスの needs-fix が schema 検証で落ち、monitor の結果ごと失われてゲートが走らなくなるのを防ぐ。ホストは 1 件以上かだけを見る）。
- **数える値**: 合図のあと、fix の前に `observe-pr.sh --mode failed-checks --base <base>` の署名済み封筒（`merge:failed-checks:#N`。haiku・取り直しは sonnet）で、HEAD の不合格のチェック名（`names`）と、同じ名前の base の最新コミットでの結論（`baseVerdict`。`names` と同じ順・同じ長さ。3 = 不合格 / 2 = 未完了 / 1 = 合格 / 0 = その名前が無い）・その sha（`baseSha`）・base の取得失敗（`baseErr`。1 のとき結論は全部 0 で、PR 側の名前は残る）を取り直す。monitor の申告の名前は数えない。名前は check-run の `name` と commit status の `context` で、`checks --until settled` と同じ分類・重複排除（`lib/observe-checks-lib.sh`。`app.id` が null の check-run は同名でも畳まない）。base の読み取りは GraphQL 1 クエリ（`lib/base-checks-lib.sh`。base 最新コミットの `statusCheckRollup.contexts`。読み取りだけで、値は `-f` / `-F` の変数で渡す）。封筒に入れるのは安全な文字集合（先頭が英数字・英数字と空白 `. _ : / ( ) + , = @ # [ ] -`・100 文字以内）に合う名前だけで、合わないものは `unsafe` に数えるだけにする。
- **判定**: ホストの純粋関数 `baseRedDecision`。PR の HEAD で不合格の名前ごとに base の結論を見る。結論 3（base の最新コミットでも不合格）の名前が 1 つでもあれば、その PR を 1 件目から fix を起動せず `blocked`（`base-red`）で止める。結論 0（無い）・2（未完了）・1（合格）と base の取得失敗は新しく止めない（名前の一致だけでは止めない）。`args.aggregateChecks` に宣言した集約チェックの名前は証拠にも控えにも使わない（G0 が全体の合格の代理にする名前で、個別の失敗の証拠ではないため）。除外は名前だけで行い、`path`・blob sha・tree の照合は G0（merge-gate）の役割でここでは行わない。名前の除外は止める対象を減らす向きにしか働かない。
- **新規着手の控え**: 控えは名前ごとの集合（`baseRedHeld`: チェック名 → 止めた PR の集合。`baseRedHold` は `{ checks, prs }` の派生ビュー）。止めたら名前を足す（別のチェックの停止は和集合で、先の控えを置き換えない）。控えている間は実装の新規着手を控える（halt とは別。再開・verify-close は止めない）。未着手のノードの note に理由が出る。控えている名前で落ちた PR は、base の結論が 1（合格）になるまで止め続ける（結論 0・2 でも維持する）。
- **解除と再観測**: 控えを解く根拠は、base の最新コミットでその名前の成功（結論 1）を観測したことだけ。PR の CI の通過（`ready` 等）では解かない（PR の CI が通っても base の失敗は直らない）。再観測は `observe-pr.sh --mode base-checks --all-names`（`base-red:recheck:#N`。haiku・取り直しは sonnet。名前は渡さない）。スクリプトは base の最新コミットのチェックを全ページ読み、ある名前すべて（安全な形のものだけ。重複なし・昇順）と名前ごとの結論（1〜3）を返す。ホストは控えている名前を回して payload を引き（純粋関数 `baseVerdictsFor`。payload に無い名前は 0 = 無い）、結論 1 の名前だけを解く。1 回の再観測は観測 1 回で控えている名前を件数に依らず全部判定するので、控えにもチャンクにも上限を置かない（以前の 1 回 40 件の上限は、3 PR × 20 件の控えの残り 20 件を drain の後も解けないまま残した）。観測できなかった再観測は控えを変えず、理由をログと終了時の案内に出す。呼び出し数は `../agent-call-budget/counting-and-stop.md` の「base 側の失敗のゲートの再観測」。合図は (1) マージ成功・CI の通過（signal。ラン開始時の観測を含めて `BASE_RED_RECHECK_MAX`（6）回まで）、(2) 実行中が 0 になる直前（drain。signal の上限とは別枠でラン全体 1 回。解けたら break せず着手を続ける）。観測中の Promise は並行する合図で共有し、1 回だけ観測する。解いたら同じランで新規着手を再開する。上限の判定は純粋関数 `baseRedRecheckAllowed` で、待ちも時計も使わない。解除のログは base の sha と名前だけで PR 番号を書かない。返却値 `baseRed`（`{ checks, prs, active, baseSha, released }`）の `released` は解いた名前。
  - **応答を待つ間に足された名前は、その応答では解かない（Issue #1156・現状維持）**: 1 回の再観測が突き合わせるのは、発行前の控えの名前だけ（`recheckBaseRed` が観測の前に取る `names`）。応答を待つ間に別の PR の failed-checks 観測が足した名前は、応答で結論 1 でも解かず、次の再観測（signal の残りか drain）が判定する。観測時刻で比べる案は採らない。(1) Workflow ランタイムに時計がなく（`Date.now()` は使えない）、payload にも観測の順序を示す値がない。(2) 足された名前は base の最新コミットでの不合格の観測が根拠で、待機中の応答はそれより前に base を読んだかもしれず、その 1 は古い観測かもしれない（`baseSha` が同じでも再実行で結論は反転し得て、違っても祖先関係を別に取らないと順序は決まらない）。(3) 足した後に発行される再観測は、発行順だけで新しさが保証される。影響は止める向き（控えが次の再観測まで残る）だけで、誤マージは起きない。drain は観測中の Promise を共有しない: signal の再観測は実行中の per-issue タスクの中で `await` されるので、実行中が 0 になる時点で観測中のものは残っていない。残る限界は、signal の上限と drain を使い切った後に足された名前がランの終わりまで残ることで、次のランは開始時の観測で確かめ直す（待機中かどうかに依らない）。payload に観測順の値を足せば解ける（`observe-pr.sh` の 2 モードの payload・ホストの分類・bash 3.2 / 5 のテスト・信頼モデルに及ぶ）ので、その値が入るときに見直す。固定: 結合 R5・変異 SP49。
- **状態ファイルとの往復**: 止めた PR のチェック名は `baseRedChecks`（5 件まで）に書く。ラン開始時に、open の issue の `baseRedChecks`（`pr > 0`。`status`・`strandedKind` は見ない）の名前を 1 回だけ base で観測し（再観測と同じ `--all-names` の観測で、再観測の上限に数える。`dryRun` では観測しない）、結論 3 のものだけを記録していた PR と一緒に控えへ入れる。結論が 3 でない・観測できない名前は控えず、古い記録だけでは止めない。base-red 以外の終端は同じ書き込みで `baseRedChecks: []` を書く（ゲートが有効なときだけ。古い記録を減らす）。
- **観測できないとき**: 封筒の照合・取得・形の失敗、base の取得失敗はゲートを飛ばして（新しく止めずに）従来どおり fix へ進む（このゲートは空回りを省くためのもので、止めないときの最悪は従来の挙動 = fix の上限で有界）。再観測の失敗は控えを変えない。
- **残る限界**: base の最新コミットで落ちているが PR の失敗の原因とは別の理由（同名の別ジョブ等）の場合も止める（止める向きにだけ働き、次のランで monitoring から再開する）。base の最新コミットはチェックが終わっているとは限らず、未完了（結論 2）の間は新しく止めない。GraphQL の実コスト（`rateLimit.cost`）は未測定で、クエリは偽 gh でしか検証していない（`../api-rate-limit.md`）。マージ判定（merge-exec・merge-gate）には控えも base の結論も渡さない。

### 対象外と記録したスレッドだけが残った PR

- **背景**: fix が `outOfScopeComments` に記録したスレッドは返信も resolve もしないので、マージ条件（全スレッドの resolve）を満たさない。記録済みの threadId はログの重複を省くのにしか使われず、同じスレッドで fix が繰り返し起動された。
- **判定**: monitor の全件の観測（`unresolved-comments` で一覧が 1〜19 件。`isFullThreadScan`）で、未解決スレッドの threadId がすべて記録済み（`outOfScopeSeen`）なら、fix を起動せず `blocked`（`out-of-scope-threads`）で止める。fix の回数の上限判定より前に置く。一覧が上限の 20 件で切れていて全件が記録済みのときは、全件の観測ではない（一覧の外に別の未解決スレッドが残り得る）が、記録済みを外すと fix に渡す指摘が空になるので、`unresolved-comments` に限り同じ分類で止める（理由に「上限で切れた」と書く）。`needs-fix` は CI の失敗の要約が残るので止めない。止める理由と `strandedPrs` の `threads` に、検証を通った URL と記録の理由を載せる。
- **入力から外す**: 記録済みと未記録が混ざるときは、記録済みのスレッドを fix の入力（`finding.unresolvedComments`）から外し、外した threadId だけをプロンプトに示す。
- **信頼境界**: 記録は fix の自己申告なので、止める向きにだけ使う。monitor・merge-exec には従来どおり渡さない。P0/P1・セキュリティを対象外にしない方針は fix の手順にあり、ホストは重要度を読まない。

### 観測の失敗の再試行（`args.observeRetryWaitSeconds`）

- **背景**: 監視中に gh の check-runs の取得が続けて失敗すると、監視エージェントが `blocked` を返し、その PR はそのランで止まった。
- **合図**: monitor の `blocked` / `quality` に、`observeFailed: true`（観測コマンドの取得失敗だけが理由。自己申告）が付くか、手順 2 の checks 封筒が取得失敗（`err:1`。照合を通ったスクリプトの出力）だった。
- **動き**: `observeRetryWaitSeconds`（既定 60 秒）待ってから同じランの中で監視し直す。回数は `OBSERVE_FAIL_RETRY_MAX`（2）で、監視の回数（`monitorsLeft`）は消費しない。救済ラウンドの予約は持ち越す。上限に届いたら従来どおり `blocked` で終え、分類 `observe-failed` を返す。`unrecoverable`・`unbound` は再試行しない。
- **信頼境界**: 合図が偽でも、監視を最大 2 回余分に回すだけ（マージ判定には関わらない）。

### 止まった PR の分類（`strandedPrs`）

Merge ループの終端（`failMergeTerminal`）は分類を固定語彙の 1 欄 `strandedKind`（`base-red` / `out-of-scope-threads` / `fix-budget-exhausted` / `observe-failed`。どれでもなければ `''`）として状態ファイルへ書き、monitoring 再開の同期で `''` に戻す。`base-red` の終端だけは、次のランの開始時に base で確かめ直すチェック名（`baseRedChecks`。安全な文字集合に合う名前を 5 件まで）を 1 欄で併せて書く。それ以外のチェック名・URL・理由などの自由文は欄にせず、note と返却値にだけ載せる（読込エージェントの書き写しを増やして照合に落ちないようにするため。note を射影から外した理由と同じ）。終了時は、開始時の状態ファイルの記録に、このランで書けた `status` / `pr` / `strandedKind` の写し（`updateStateDetailed` と終了時の一括書き込みが成功した patch だけ）を重ね、issue が merged / closed でない PR を返却値 `strandedPrs` に入れる。`status` は issue 処理の状態で PR 自体の状態ではないため、PR 自体が open かは確かめていない。このランで PR の state を観測できたもの（merge-verify が MERGED を確かめたがイシューのクローズを確認できなかった PR、merge-exec が `pr-closed` を返した PR）だけを、観測値（`strandedPrState`。状態ファイルへは書かない）で一覧から除く。観測の無い項目（前のランの保存値だけのもの、monitor が CLOSED とみて止めたものなど）は除かず、閉じた PR も入り得る。状態ファイルに `pr` が無い未監視の PR（`unmonitoredPrs`）も含める。`notifyBlocked: true` のルート issue へのコメントには番号と固定の分類だけを載せる。
