# opt-in テスト実行記録ゲート（Issue #495）

本書は [automerge-design.md](../automerge-design.md)（索引）から分けた主題別ファイル。opt-in テスト実行記録ゲート（記録の HEAD sha 束縛・`optinFixState`・latch の fail-closed 停止）を置く。他のファイルの節を指すときはファイル名と節名で書く。

## opt-in テスト実行記録ゲート（Issue #495）

`#[ignore]` 付きテストや opt-in の e2e ターゲットのように既定の CI・テストでは走らないテストを
受入条件に含むイシューについて、イシュー本文の宣言（`<!-- optin-tests: ... -->`）に基づき、
実装エージェントへ実行と記録を必須化し、マージ前に PR 本文の pass 記録を確認するゲート。
宣言が無いイシューでは一切の分岐に入らない（既定無効）。

**ゲートは merge-exec の内部ではなく直前のホスト側 choke point に置く**: merge-exec は Issue 本文・
PR 本文・レビュー本文を一切読まないコンテキスト分離契約を持つ（`MERGE_CONTEXT_COMMON` と冒頭の権限境界段落、
本書の「監視とマージ実行の分離」節）。ここに PR 本文の取得を足すと契約に例外が増えるため、
merge-exec に到達する前に同じ合格条件で止める。`mergeExecutePrompt` / `MERGE_EXEC_SCHEMA` /
`classifyMergeExecDispatch` はこのゲートのために変更しない。

**観測は別コンテキストの読み取り専用エージェント（`optin-record-verify:#N`。`observeOptinRecord`）が
`observe-pr.sh --mode optin-record` を実行して行う**（Issue #603。`../script-trust-observe-gates.md` 参照）。
PR 本文はスクリプトの中だけで読み、宣言コマンドごとの pass / 非 pass マーカー行数のみが封筒に載る。
ホスト側 `classifyOptinRecordGate` は「pass 行が 1 件以上、かつ同一コマンドの pass 以外の記録行が 0 件」を
合格条件とし、取得失敗・件数不一致・非整数・負数はすべて不合格側へ倒す（fail-closed）。合格は、別のエージェント
（`optin-record-reverify:#N`。sonnet から始める）・別の nonce で取り直した 2 回目と `headSha`・全件数が
完全に一致したときだけ採り、2 回目の失敗・不一致は merge-exec を起動せず `blocked` にする（Issue #804）。
単独の観測の捏造・誤りは検出するが、2 回とも同じ値の捏造は検出しない。merge-gate 側で数え直さない理由は
`../script-trust-observe.md` の `optin-record` の例外の節。

**記録は実装エージェントの自己申告であり、権限境界・品質保証ではない（手続き遵守ゲート）**。
PR 本文は write 権限者が編集できるため偽の pass 記録は原理的に排除できない。マージ可否の実強制は
G0（サーバー側 branch protection の実測）が担い、本ゲートはそれに重ねる手続き上の確認にすぎない。

### 記録の HEAD sha 束縛（PR #503 3 巡目 codex P1）

マーカー行が HEAD を束縛しないと、テストを再実行しない base 取り込み（`baseMergePrompt`）で HEAD が進んだ後も
古い pass が合格してしまう。そこでマーカー行に検証対象の HEAD sha を刻む。書式は
`<!-- optin-test-record: <40 桁 sha> <pass|fail|not-run> <コマンド> -->`（`optinRecordMarkerLine(sha, result, command)`）。
記録を書くエージェント（`prCreatePrompt` 手順 0d・`optinRecordUpdateInstructions` 手順 a）は
`git rev-parse HEAD` で push した HEAD を取得して埋め込む。

- 観測スクリプトは `gh pr view --json body,headRefOid` を単一呼び出しで取得し、headRefOid を 40 桁 sha として
  検証できなければ取得失敗（`err:1`、ホストでは `fetchFailed: true` と同じ扱い）で全件不合格にする。
- 妥当なら宣言コマンドごとに、その headRefOid に対する pass / fail / not-run を `-cxF` で数える。
  sha が一致しない行は集計から外れ、古い記録は「存在しないもの」として不合格側へ倒れる。
- **TOCTOU 対策**: merge-exec へ期待 HEAD sha（`expectedHeadSha`）を渡し、自己取得した headRefOid との
  不一致は `reason: head-moved` で辞退する（次ラウンドの monitor が観測し直す）。`--match-head-commit` には
  merge-exec 自身の自己取得値だけを使い、`expectedHeadSha` は一致条件を追加するだけでマージ許可を広げない。
  宣言が無いイシューでは空文字で、`mergeExecutePrompt` の出力は不変（回帰テストの群 E が分離契約の退行を検査する）。
- **base 取り込み経路はテストを再実行しない**。記録は sha 不一致で無効になり、次のゲート確認は不合格になる。
  ホストはこれを既存の `blocked`（`blockedReason: quality`）として扱い、fix へ自動で回す専用の再ディスパッチは
  持たない（停止性・fixCount 予算を変える状態遷移になるため）。人間または別ラウンドの fix が現在の HEAD で
  記録を更新すれば、次回の monitoring 再開で解消する。後述の latch 由来の不合格にも同じ扱いを適用し、
  復旧経路は同節の 2 つに限る。

### post-push fix の実測の永続化（`optinFixState`。PR #503 2 巡目 codex P0 → 3 巡目で headSha を追加）

Merge ループの post-push fix（`pushAfterFix: true`）が opt-in テストを再実行した結果は
`lastFixOptin`（プロセスローカル。`{ runs, headSha }`）に保持し、`combineOptinRecordGate` で PR 本文ベースの
判定と AND する。マーカーが sha に束縛されているためこれは多層防御であり、`fixOptin.headSha` が観測済みの
headRefOid と一致する場合だけ働く。headSha を確定できた上で HEAD が進んだ不一致は override せず、PR 本文側の
sha 束縛判定に委ねる（古い実測で新しい HEAD を永久に止めない可用性配慮）。「そもそも headSha を確定できなかった」
場合は別扱いで、下記の `unbound` とする。

- **再開で失われない**: プロセスローカル変数は monitoring / blocked からの再開で失われ、PR 本文更新が失敗・省略
  されていると古い pass だけで通過し得る。そこで post-push fix が `pushed: true` を報告したラウンドごとに
  `updateState` で `optinFixState: { attempted: true, runs: [...], headSha }` を永続化し（`fixCount` /
  `baseMergeCount` と同じ非終端 updateState 呼び出しに相乗り）、再開時は `restoreOptinFixState` が
  `runMergeLoop` の `initialFixOptin` として引き継ぐ。
- **`unbound`（fail-closed）**: `attempted: true` なのに `runs` を復元できない、または `headSha` が `sanitizeSha`
  を通らない場合は、宣言コマンド全件を `not-run` とみなす合成配列に `unbound: true` を立てる。`unbound` は
  headSha 一致判定をスキップし、現在の HEAD が何であれ無条件で不合格にする。ライブ側で `optinHeadSha` が
  未報告・不正だった場合も同じ経路を通り、永続化値にも `unbound` が含まれる。宣言が無い、または `attempted` が
  無い（post-push fix を実行していない再開）場合は `null` を返し、PR 本文のみで判定する。
- **書込み失敗**: `optinFixStatePatch` が設定されたラウンドの `updateState` は戻り値を確認し、失敗時は
  `cleanupWorktree` なしで 1 回再試行、それでも失敗なら `failMergeTerminal` で `blocked` 終端する。
  `failMergeTerminal` 自身の終端 `updateState` にも `lastFixOptin` から合成した `optinFixState` を含める。
- **復旧**: `references/recovery/optin-and-tree-fetch.md`「opt-in テスト記録不足による blocked からの復旧」節。現在の HEAD sha で
  PR 本文の記録を書き直す。`optinFixState` の実測が残る場合は、宣言テストが pass する新コミットの push で
  置き換えるか、人間が確認して GitHub 上で手動マージする。状態ファイルを手で書き換えて迂回する手順は存在しない
  （次節）。

### opt-in 記録 latch は fail-closed で停止する（PR #503 4 巡目 codex P1 → 5 巡目 codex P0）

`combineOptinRecordGate` の override（`lastFixOptin` の非 pass・`unbound` による強制不合格）が働いている状態を
**latch** と呼ぶ。PR 本文の編集や再実行・再監視だけでは、HEAD が変わらない限り毎ラウンド同じ判定になり解除できない。

**判定は `isOptinLatchActive` が行うが、マージ許可には影響させない。** `optinGateHeadSha`（観測した現在の
headRefOid）が `sanitizeSha` を通らなければ `false`。確定していれば、`lastFixOptin.unbound === true`、または
`lastFixOptin.headSha` が `optinGateHeadSha` と一致して `runs` に非 pass がある場合を latch と判定する。
結果は終端メッセージの出し分け（latch 固有の説明）にのみ使い、常に `blockedReason: quality` の `blocked` で終端する。

**latch を自己申告で自動解除する経路は設けない**（オーナー方針）。fix が `pushed: false` で終わっても、fix 自身の
`optinTestRuns` / `optinHeadSha` とホストが独立観測した head の一致だけでは解除しない。期待 SHA は fix
プロンプトに提示されるため、SHA の一致は「そのテストを実際に実行した」証明にならず、ホストは fix のテスト実行を
直接観測できない。観測できない結果に依存する判定を自動で緩めないことが安全側であり、latch による停止はバグではなく
意図した挙動である。解除はホストが観測できる 2 経路に限る。

1. **新しいコミットを push する**: post-push fix が宣言テストを再実行して pass し push が成立すると、新 HEAD の sha に
   束縛された記録へ `optinFixState` が置き換わり（`f.pushed === true` 分岐）、latch は自動的に解消する。
2. **人間が内容を確認して GitHub 上で手動マージする。**

**状態ファイルの `optinFixState` を手で削除・書き換えて latch を迂回する手順は用意しない**（安全弁の迂回になるため）。
終端メッセージ・`references/recovery.md`・`SKILL.md` のいずれにも書かない。

**手動マージによる復旧 (2) は、従来は機能していなかった（Issue #509）。** 手動マージ直後の monitor ラウンドは
`state: MERGED` を検出して `ready` を返すが、`allowMerge` が `!recoveryOnly` だけで決まり `true` のままだったため、
opt-in ゲートが記録不足で再び `failMergeTerminal(..., 'blocked')` となり、`merge-exec` の already-merged 判定に
到達できなかった。現在は、新規マージ経路（`!recoveryOnly`）かつ opt-in 宣言があるときに限り、ゲートより前に
`mergeVerifyPrompt` / `MERGE_VERIFY_SCHEMA`（新しいプロンプト・スキーマは追加しない）で PR の現在状態を独立確認する。
`MERGED` なら `prAlreadyMerged` として `allowMerge` を `false` へ狭め、ゲート用エージェントを起動せず `recoveryOnly`
と同じ回復専用文面（変更系コマンドを含まない）で `merge-exec` を呼ぶ。判定不能（例外・`MERGED` 以外）はすべて
`prAlreadyMerged = false` に倒し、ゲートは従来どおり起動する（fail-closed。新規マージの許可条件は広げない）。

**宣言コマンドの許可は承認一覧（`args.optinTestCommands`。最大 20 件）との完全一致だけを根拠にする（A03）。**
宣言はイシュー本文（非信頼データ）由来で、実装エージェントがそのまま実行する。許可ランナーに `make` / `npm run` /
`yarn run` / `deno task` のような任意タスクのディスパッチャーが含まれるため、形式検証だけでは `make deploy` や
`go test -exec=x ./...` のような値を閉じられない。そこで根拠を「形式が正しいか」ではなく「起動時に人間が明示した
承認一覧に正規化後の文字列が完全一致で含まれるか」とする。

- 承認一覧の各要素は起動時に `validateOptinCommandForm` で検証し、1 件でも不合格なら起動時エラーで停止する
  （`args.externalChecks` と同じ厳格さ。誤記を黙って読み替えない）。検査は文字集合・改行拒否・`..` 拒否・`//` 拒否・
  先頭トークンの許可ランナー・一部ランナーの第 2 トークン制約。
- `..` 拒否（`hasParentPathTraversal`）は `/(^|[^.])\.\.([^.]|$)/` で「前後が `.` でない `..`」を直接判定する。
  区切り文字を列挙する方式では `make -C..` や `pytest -I../x` のような接着形がすり抜ける。`go test ./...` は
  誤検出しない。
- `mvn`（`:` を 2 個以上含む GAV 形式ゴール）と `deno`（`npm:` / `jsr:` / `http:` / `https:` の指定子）は、第 2 トークン
  制約だけでは任意プラグイン実行・外部コード取得を塞げないため、専用の追加拒否（`hasMavenGavGoal` /
  `hasDenoRemoteSpecifier`）を持つ。
- イシュー本文側の `parseOptinTestDeclarations` は、宣言値の正規化（水平空白の畳み込み）と承認一覧との文字列完全一致
  だけを行い、形式検証は再実施しない。一致しない宣言・承認一覧が未指定 / `[]` での宣言・宣言件数上限（10 件）超過は
  すべて実装起動前に `blocked` で停止する（不合格値を捨てて宣言なし扱いにするとゲートが黙って無効化され fail-open になる）。

**`recoveryOnly`、または新規マージ経路で PR が既に `MERGED` と独立確認できた場合（`prAlreadyMerged`。Issue #509）は
ゲート用エージェントを起動しない**（前者は新規マージをしない経路にゲートを課す意味がなく、後者は復旧手段 (2) を
機能させるため）。宣言がある場合はホストが終端 note へ確認依頼のログを残すのみで、追加のエージェント呼び出しは行わない。
